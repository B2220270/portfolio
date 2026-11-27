#include <stdio.h>
#include <stdlib.h>

struct Link{
    int data;
    struct Link *next;
};

struct Link *head;

struct Link *newLink (int data){
    struct Link *nLink = (struct Link*)malloc(sizeof(struct Link));
    nLink->data = data;
    nLink->next = NULL;
    return nLink;
}

void insert(int data){
    struct Link *itr = head;
    struct Link *nLink = newLink(data);

    if(head==NULL){
        head = nLink;
    }
    else if(nLink->data < head->data){
        nLink->next = head;
        head = nLink;
    }
    else{
        itr = head;
        while(itr != NULL){
            if(itr->next == NULL){
                itr->next = nLink;
                break;
            }
            else if(nLink->data < itr->next->data){
                nLink->next = itr->next;
                itr->next = nLink;
                break;
            }
            else{
                itr = itr->next;
            }
        }
    }
}

void view(){
    struct Link *itr = head;
    while(itr != NULL){
        printf("(%p) %d => (%p)\n",itr,itr->data,itr->next);
        itr = itr->next;
    }
}

void deleteHead(){
    struct Link *next;
    struct Link *itr = head;
    if(head != NULL){
        next = itr->next;
        printf("(%p) %d を削除\n",itr,itr->data);  //開放するメモリのアドレスを表示
        free(itr);
        head = next;
    }
}

void deleteAll(){
    struct Link *next;
    struct Link *itr = head;
    while(itr != NULL){
        deleteHead();
        itr = itr->next;
    }
}

void deleteValue(int data){
    struct Link *itr;
    itr = head;
    struct Link *next;
    if(head == NULL){
        return;
    }
    else if(data == itr->data){
        deleteHead();
        return;
    }
    else{
        while(itr->next != NULL){
            next = itr->next;
            if(data == next->data){
                itr->next = next->next;
                printf("(%p) %d を削除\n",next,data);
                free(next);
                break;
            }
            itr = itr->next;
        }
        return;
    }
}

int main(){
    insert(3);
    insert(1);
    insert(4);
    insert(2);

    view();

    deleteHead();

    view();

    deleteValue(3);

    view();

    deleteAll();

    view();
    
    return 0;
}

