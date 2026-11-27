#include <stdio.h>
#include <stdlib.h>

struct Link{
    char* data;
    struct Link *next;
};

struct Link *head;

struct Link *newLink (char* data){
    struct Link *nLink = (struct Link *)malloc(sizeof(struct Link));
    nLink->data = data;
    nLink->next = NULL;
    return nLink;
}

int main(){
    struct Link *tmp;

    head = newLink("Apple");
    head->next = newLink("Banana");
    head->next->next = newLink("Orange");
    view();
    
    printf("\n");

    tmp = newLink("Berry");
    tmp->next = head->next->next;
    head->next->next = tmp;

    view();
    return 0;
}

void view(){
    struct Link *itr = head;
    while(itr != NULL){
        printf("(%p) %s => (%p)\n",itr,itr->data,itr->next);
        itr = itr->next;
    }
}