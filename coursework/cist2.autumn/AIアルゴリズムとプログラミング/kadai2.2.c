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

int main(){
    insert(3);
    insert(1);
    insert(4);
    insert(2);

    view();
    return 0;
}

