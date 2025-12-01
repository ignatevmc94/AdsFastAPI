from fastapi import FastAPI
from sqlalchemy import select


from schemas import (CreateAdRequest, CreateAdResponse, DeleteAdResponse,
                    GetAdResponse, SearchAdResponse, UpdateAdResponse,
                    UpdateAdRequest)

from lifespan import lifespan
from dependancy import SessionDependency
from constants import SUCCESS_RESPONSE
import models
import crud


app = FastAPI(title='Ads',
              lifespan=lifespan
              )


@app.post("/ads", response_model=CreateAdResponse)
async def create_ad(ad: CreateAdRequest, session: SessionDependency):
    ad_dict = ad.model_dump(exclude_unset=True)
    ad_orm_obj = models.Ad(**ad_dict)
    await crud.add_item(session, ad_orm_obj)
    return ad_orm_obj.id_dict


@app.get("/ads/{ad_id}", response_model=GetAdResponse)
async def get_ad(ad_id: int, session: SessionDependency):
    ad_orm_obj = await crud.get_item_by_id(session, models.Ad, ad_id)
    return ad_orm_obj.dict


@app.get("/ads", response_model=SearchAdResponse)
async def search_ad(session: SessionDependency,
                    title: str | None = None,
                    owner: str | None = None,
                    description: str | None = None
                    ):
    query = (
        select(models.Ad)
        .where(models.Ad.title == title, models.Ad.owner == owner, models.Ad.description == description)
        .limit(10000)
    )
    ads = await session.scalars(query)
    return {"results": [ad.dict for ad in ads]}


@app.patch("/ads/{ad_id}", response_model=UpdateAdResponse)
async def update_ad(ad_id: int, ad_data: UpdateAdRequest, session: SessionDependency):
    ad_dict = ad_data.model_dump(exclude_unset=True)
    ad_orm_obj = await crud.get_item_by_id(session, models.Ad, ad_id)
    for field, value in ad_dict.items():
        setattr(ad_orm_obj, field, value)
    await crud.add_item(session, ad_orm_obj)
    return SUCCESS_RESPONSE


@app.delete("/ads/{ad_id}", response_model=DeleteAdResponse)
async def delete_ad(ad_id: int, session: SessionDependency):
    ad_orm_obj = await crud.get_item_by_id(session, models.Ad, ad_id)
    await crud.delete_item(session, ad_orm_obj)
    return SUCCESS_RESPONSE
