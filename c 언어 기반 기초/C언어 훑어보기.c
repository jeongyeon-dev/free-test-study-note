/* 코딩테스트 = 본사 방문 필기테스트로 가정한다 */

/* 
 * 포인터 기본 개념을 다시 훑어보자 
 * 역참조: 메모리 주소 => 실제 값/객체에 접근
 */
int arr[] = {10, 20, 30, 40};
int *p = arr;                    // 배열을 그대로 arr로 해버리면, 이는 배열 시작 점(idx = 0)의 주소값이 된다.

printf("%d\n", *(p + 2));        // p를 int 만큼 두 번 주소값 양?을 증가시킨다 => idx = 2 위치의 주소값의 값: 30
printf("%d\n", *p++);            // 후위 증감연산(수행 후 증감): idx = 0 위치의 주소값의 값: 10, 이후 p: idx = 1
printf("%d\n", *p);              // idx = 1의 주소값의 값: 20



/* 
 * 수명 관리 문제
 */
int* getValue() {
    int value = 10;              // 스택에 메모리가 쌓인다. 함수가 종료가 되면 변수는 사라진다
    return &value;
}

int main_0() {
    int* p = getValue();         // p는 여전히 value였던 곳의 주소값을 저장하고 있지만, 해당 위치는 더 이상 유효하지 않음
    printf("%d", *p);
}

/* 해결책 */
int* getValueAlternative() {
    int* value = malloc(sizeof(int));  // 힙 영역에 할당한다 => 추후 해제가 필요

    if (value == NULL)
        return NULL;

    *value = 10;
    return value;
}



/* 
 * 동시성 문제
 */
int count = 0;

void* worker(void* arg) {
    for (int i = 0; i < 1000; i++) {
        count++;
    }
    return NULL;
}

/* 왜 동시성 문제냐? */
pthread_create(&t1, NULL, worker, NULL);
pthread_create(&t2, NULL, worker, NULL);
/* 이런 식으로 각 스레드에서 "독립적"으로 수행이 된다 
   무엇보다, count는 "전역 변수"이기 때문에, 스레드들 끼리 공유를 하게 된다 
   여기서 흔히 lost update와 같은 문제가 발생 가능 */

/* 해결 방법: 원자적 연산을 수행하도록 atomic_int를 사용하거나, 
   뮤텍스로 하나의 스레드만 접근하도록 만드는 방식이 있다 */