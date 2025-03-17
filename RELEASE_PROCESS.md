# GitHub 릴리스 프로세스

## 단계

1. `my_project/version.py` 파일의 버전을 업데이트합니다.

    - 버전 문자열의 형식은 다음 자료를 따라야합니다. [python versioning](https://packaging.python.org/en/latest/discussions/versioning/)
    - `my_project/version.py` 에는 local version이 포함되어서는 안됩니다. (ex: 1.3.4+cu121 허용 x)

2. 릴리스 스크립트를 실행합니다:

    ```bash
    bash ./scripts/release.sh
    ```

    - 이 스크립트는 `version.py` 파일의 변경사항을 커밋하고, git에 `release/v<version>` 브랜치를 생성하고 origin에 push합니다.

3. Pull Request 생성

    - 이후 Pull Request를 생성하면 GitHub Actions에서 릴리즈를 위한 Source build workflow를 시작합니다.
    - Workflow가 모두 성공적으로 수행되고, Pull Request가 머지되면 tag 생성 및 release 생성 workflow가 트리거됩니다.
    - 모든 작업이 완료되면 github의 release와 pypi의 wheel 파일이 생성됩니다.
