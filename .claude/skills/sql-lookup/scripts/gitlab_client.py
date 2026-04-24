# -*- coding: utf-8 -*-
"""
GitLab API 客户端
提供 tree 列表、文件获取、最后更新时间查询
"""

import os
import requests
from typing import Optional

_GITLAB_BASE = "https://git.transsion.com/api/v4"
_TOKEN: Optional[str] = None
_PROJECT: Optional[str] = None
_BRANCH: Optional[str] = None


def init(token: str, project: str, branch: str = "master"):
    global _TOKEN, _PROJECT, _BRANCH
    _TOKEN = token
    _PROJECT = project
    _BRANCH = branch


def _headers():
    return {"PRIVATE-TOKEN": _TOKEN} if _TOKEN else {}


def _url_encoded_project():
    return _PROJECT.replace("/", "%2F") if _PROJECT else ""


def list_directory(path: str) -> list[dict]:
    """列出指定路径下的所有文件/目录（扁平列表，自动处理分页）"""
    url = f"{_GITLAB_BASE}/projects/{_url_encoded_project()}/repository/tree"
    all_entries = []
    page = 1
    while True:
        params = {"path": path, "ref": _BRANCH, "per_page": 100, "page": page}
        resp = requests.get(url, headers=_headers(), params=params, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        if not data:
            break
        all_entries.extend(data)
        if len(data) < 100:
            break
        page += 1
    return all_entries


def get_file(path: str) -> str:
    """获取文件内容（raw 文本）"""
    url = f"{_GITLAB_BASE}/projects/{_url_encoded_project()}/repository/files/{path.replace('/', '%2F')}/raw"
    params = {"ref": _BRANCH}
    resp = requests.get(url, headers=_headers(), params=params, timeout=30)
    resp.raise_for_status()
    return resp.text


def get_file_last_commit(path: str) -> Optional[str]:
    """获取文件最后一次提交的日期（ISO 8601）"""
    url = f"{_GITLAB_BASE}/projects/{_url_encoded_project()}/repository/commits"
    params = {"path": path, "ref": _BRANCH, "per_page": 1}
    resp = requests.get(url, headers=_headers(), params=params, timeout=30)
    if resp.status_code == 200 and resp.json():
        return resp.json()[0]["committed_date"]
    return None
