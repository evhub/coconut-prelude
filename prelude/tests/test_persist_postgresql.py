#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3caa7fa2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_persist_postgresql.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Database.Persist.Postgresql, with those of persistent-postgresql."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import pure  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #10 (line in Coconut source)
from prelude.Data.Time import DiffTime  #11 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #11 (line in Coconut source)
from prelude.Data.Time import UTCTime  #11 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #11 (line in Coconut source)
from prelude.Data.Pool import destroyAllResources  #12 (line in Coconut source)
from prelude.Data.UUID import UUID  #13 (line in Coconut source)
from prelude.Database.Persist.Postgresql import Asc  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import Cascade  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import SetNull  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import createPostgresqlPool  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import get  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import insert  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import rawExecute  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import runSqlPool  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import Entity  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import Key  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import PgInterval  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import PostgresArray  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import PostgresConf  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import SqlOther  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import SqlPersistT  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import copyField  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import copyUnlessEmpty  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import copyUnlessEq  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import copyUnlessNull  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import entity  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import entityFields  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import excludeNotEqualToOriginal  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import insertMany_  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import insert_  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import migrateEnableExtension  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import migrateModels  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import mockMigration  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import rawSql  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import runMigrationSilent  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import selectList  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import showMigration  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import upsertManyWhere  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import upsertWhere  #14 (line in Coconut source)
from prelude.Database.Persist.Postgresql import _coconut_op_U3d_U3d_U2e  #49 (line in Coconut source)
from prelude.Database.Persist.Postgresql import _coconut_op_U21_U3d_U2e  #49 (line in Coconut source)
from prelude.Database.Persist.Postgresql import _coconut_op_U3d_U2e  #49 (line in Coconut source)
from prelude.Database.Persist.Postgresql import _coconut_op_U2b_U3d_U2e  #49 (line in Coconut source)
from prelude.tests.databases import on_new_postgres  # NOQA (a fixture)  #55 (line in Coconut source)
from prelude.tests.postgres_server import PostgresServer  #56 (line in Coconut source)
from prelude.tests.postgres_server import can_run  #56 (line in Coconut source)
from prelude.tests.helpers import raised  #57 (line in Coconut source)


@entity(unique=[("name",),])  #60 (line in Coconut source)
class Item(_coconut.NamedTuple("Item", [("name", 'str'), ("description", 'str'), ("price", 'Maybe[int]'), ("quantity", 'Maybe[int]')])):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('name', 'description', 'price', 'quantity')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        name: str  #61 (line in Coconut source)
        description: str  #61 (line in Coconut source)
        price: Maybe[int]  #61 (line in Coconut source)
        quantity: Maybe[int]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, description, price, quantity,) = _coconut.data_field_getters(4)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'description', 'price', 'quantity'))  #61 (line in Coconut source)


I = entityFields(Item)  #69 (line in Coconut source)
item1 = Item("item1", "", Just(3), nothing)  #70 (line in Coconut source)
item2 = Item("item2", "hello world", nothing, Just(2))  #71 (line in Coconut source)
items = [item1, item2]  #72 (line in Coconut source)


def after(on_database: T.Any, *actions: T.Any) -> T.List[Item]:  #75 (line in Coconut source)
    """The items that are there, in the order of their names, after actions."""  #76 (line in Coconut source)

    @do  #78 (line in Coconut source)
    async def result() -> SqlPersistT[T.Any]:  #79 (line in Coconut source)
        await runMigrationSilent(migrateModels([Item,]))  #80 (line in Coconut source)
        await reduce((seqM), actions)  #81 (line in Coconut source)
        return selectList(Item, [], [Asc(I.name),])  #82 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(result, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #78 (line in Coconut source)


    return [row.entityVal for row in on_database(result())]  #84 (line in Coconut source)


# upsertWhere:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #75 (line in Coconut source)


def test_upsertWhere(on_new_postgres: T.Any) -> None:  #90 (line in Coconut source)
    change = (_coconut_op_U3d_U2e)(I.description, "I am a new description")  #91 (line in Coconut source)
    assert after(on_new_postgres, upsertWhere(item1, [change,], [])) == [item1,]  #92 (line in Coconut source)
    other = Item("item1", "i am an inserted description", Just(1), Just(2))  #93 (line in Coconut source)
    assert after(on_new_postgres, insert_(item1), upsertWhere(other, [change,], [])) == [  #94 (line in Coconut source)
        item1._replace(description="I am a new description"),]  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_upsertWhere)  #90 (line in Coconut source)


more = [it._replace(quantity=it.quantity.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))) for it in items]  #99 (line in Coconut source)
friends = Item("item3", "hi friends!", nothing, nothing)  #100 (line in Coconut source)
add_one = (_coconut_op_U2b_U3d_U2e)(I.quantity, Just(1))  #101 (line in Coconut source)


@pytest.mark.parametrize("records, copies, updates, filters, expected", [  #104 (line in Coconut source)
    ([friends, *items], [copyField(I.description),], [], [], [*items, friends]),  #105 (line in Coconut source)
    (items, [], [add_one,], [], more), (  #106 (line in Coconut source)
        [it._replace(quantity=Just(0), price=it.price.__fmap__((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))) for it in items],  #108 (line in Coconut source)
        [copyUnlessEq(I.quantity, Just(0)), copyField(I.price)], [], [],  #109 (line in Coconut source)
        [it._replace(price=it.price.__fmap__((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())))) for it in items]),  #112 (line in Coconut source)
    ([friends, *items], [], [], [], [*items, friends]),  #114 (line in Coconut source)
    ([friends, *items], [], [], [(_coconut_op_U3d_U3d_U2e)(I.description, "hi friends!"),], [*items, friends]), (  #115 (line in Coconut source)
        [friends, *items], [],  #117 (line in Coconut source)
        [add_one,], [(_coconut_op_U3d_U3d_U2e)(  #119 (line in Coconut source)
        I.description, "hi friends!"),],  #120 (line in Coconut source)
        [*items, friends]), (  #121 (line in Coconut source)
        [friends, *items], [],  #124 (line in Coconut source)
        [add_one,],  #126 (line in Coconut source)
        [excludeNotEqualToOriginal(I.description),],  #127 (line in Coconut source)
        [*items, friends]),  #128 (line in Coconut source)
    ([friends, *items], [], [add_one,], [], [*more, friends]), (  #130 (line in Coconut source)
        [friends, *items],  #132 (line in Coconut source)
        [copyUnlessEq(I.description, "hi friends!"), copyField(I.price)],  #133 (line in Coconut source)
        [add_one,], [(_coconut_op_U21_U3d_U2e)(  #134 (line in Coconut source)
        I.description, "bye friends!"),],  #135 (line in Coconut source)
        [*more, friends]), (  #136 (line in Coconut source)
        [Item("item1", "", nothing, Just(9)), Item("item2", "new", Just(1), nothing)], [  #139 (line in Coconut source)
            copyUnlessEmpty(I.description),  #141 (line in Coconut source)
            copyUnlessNull(I.price),  #142 (line in Coconut source)
            copyUnlessNull(I.quantity)], [], [],  #143 (line in Coconut source)
        [Item("item1", "", Just(3), Just(9)), Item("item2", "new", Just(1), Just(2))]),  #147 (line in Coconut source)
    ([], [copyField(I.price),], [], [], items)])  #149 (line in Coconut source)
def test_upsertManyWhere(  #151 (line in Coconut source)
    on_new_postgres: T.Any,  #152 (line in Coconut source)
    records: T.List[Item],  #153 (line in Coconut source)
    copies: T.Any,  #154 (line in Coconut source)
    updates: T.Any,  #155 (line in Coconut source)
    filters: T.Any,  #156 (line in Coconut source)
    expected: T.List[Item]  #157 (line in Coconut source)
    ) -> None:  #158 (line in Coconut source)
    assert after(  #159 (line in Coconut source)
        on_new_postgres,  #160 (line in Coconut source)
        insertMany_(items),  #161 (line in Coconut source)
        upsertManyWhere(records, copies, updates, filters)  #162 (line in Coconut source)
        ) == expected  #163 (line in Coconut source)


# Types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_upsertManyWhere)  #104 (line in Coconut source)


class Sample(_coconut.NamedTuple("Sample", [("interval", 'PgInterval'), ("tags", 'PostgresArray[str]'), ("numbers", 'PostgresArray[int]'), ("when", 'UTCTime'), ("code", 'UUID'), ("photo", 'bytes'), ("ratio", 'float'), ("maybe", 'Maybe[bool]')])):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('interval', 'tags', 'numbers', 'when', 'code', 'photo', 'ratio', 'maybe')  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        interval: PgInterval  #169 (line in Coconut source)
        tags: PostgresArray[str]  #169 (line in Coconut source)
        numbers: PostgresArray[int]  #169 (line in Coconut source)
        when: UTCTime  #169 (line in Coconut source)
        code: UUID  #169 (line in Coconut source)
        photo: bytes  #169 (line in Coconut source)
        ratio: float  #169 (line in Coconut source)
        maybe: Maybe[bool]  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interval, tags, numbers, when, code, photo, ratio, maybe,) = _coconut.data_field_getters(8)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interval', 'tags', 'numbers', 'when', 'code', 'photo', 'ratio', 'maybe'))  #169 (line in Coconut source)


def test_types(on_new_postgres: T.Any) -> None:  #181 (line in Coconut source)
    samples = [  #182 (line in Coconut source)
        Sample(  #183 (line in Coconut source)
            PgInterval(NominalDiffTime(seconds * 10**12)),  #184 (line in Coconut source)
            PostgresArray(tags),  #185 (line in Coconut source)
            PostgresArray([1, -2, 3][:n]),  #186 (line in Coconut source)
            UTCTime(fromGregorian(2015, 1, n + 1), DiffTime(n * 10**6)),  #187 (line in Coconut source)
            UUID(n * 2**100 + 7),  #188 (line in Coconut source)
            bytes(range(n * 100)),  #189 (line in Coconut source)
            n / 7,  #190 (line in Coconut source)
            maybe)  #191 (line in Coconut source)
        for n, (seconds, tags, maybe) in enumerate([  #193 (line in Coconut source)
            (0, [], nothing), (  #194 (line in Coconut source)
                -3 * 86400 - 5,  #196 (line in Coconut source)
                ["", "NULL", "a,b", 'say "hi"', "back\\slash", "{}", "é"],  #197 (line in Coconut source)
                Just(True)),  #198 (line in Coconut source)
            (10**7, ["x",], Just(False))])]  #200 (line in Coconut source)

    @do  #204 (line in Coconut source)
    async def stored() -> SqlPersistT[T.Any]:  #205 (line in Coconut source)
        await runMigrationSilent(migrateModels([Sample,]))  #206 (line in Coconut source)
        await insertMany_(samples)  #207 (line in Coconut source)
        again = await runMigrationSilent(migrateModels([Sample,]))  #208 (line in Coconut source)
        rows = await selectList(Sample, [], [])  #209 (line in Coconut source)
        return pure((again, rows))  #210 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(stored, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #204 (line in Coconut source)


    again, rows = on_new_postgres(stored())  #212 (line in Coconut source)
    assert again == []  #213 (line in Coconut source)
    assert [row.entityVal for row in rows] == samples  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #181 (line in Coconut source)


def test_arrayAgg(on_new_postgres: T.Any) -> None:  #217 (line in Coconut source)
    sql = "SELECT array_agg(x) FROM (SELECT * FROM unnest(ARRAY[{}]::{}[]) AS x) AS y"  #218 (line in Coconut source)
    read = lambda tp, xs, sql_type: rawSql(tp, sql.format(xs, sql_type), [])  #219 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #220 (line in Coconut source)
    assert on_new_postgres(read(_coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_0], "'a', 'c', 'd'", "text")) == [  #220 (line in Coconut source)
        ["a", "c", "d"],]  #221 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #223 (line in Coconut source)
    assert on_new_postgres(read(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_1], "1, 2, 3", "bigint")) == [[1, 2, 3],]  #223 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[int]]  #224 (line in Coconut source)
    assert on_new_postgres(read(_coconut.Annotated['_coconut.typing.Sequence[Maybe[int]]', _coconut_type_expr_2], "1, NULL", "int")) == [  #224 (line in Coconut source)
        [Just(1), nothing],]  #225 (line in Coconut source)


# Migrations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arrayAgg)  #217 (line in Coconut source)


@entity(table="users", defaults={"admin": "false"})  #232 (line in Coconut source)
class User0(_coconut.NamedTuple("User0", [("name", 'str'), ("admin", 'bool')])):  #233 (line in Coconut source)
    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('name', 'admin')  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        name: str  #233 (line in Coconut source)
        admin: bool  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, admin,) = _coconut.data_field_getters(2)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'admin'))  #233 (line in Coconut source)


@entity(table="users", unique=[("name",),], defaults={"admin": "true"})  #236 (line in Coconut source)
class User1(_coconut.NamedTuple("User1", [("name", 'Maybe[str]'), ("admin", 'bool'), ("age", 'Maybe[int]')])):  #237 (line in Coconut source)
    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ('name', 'admin', 'age')  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        name: Maybe[str]  #237 (line in Coconut source)
        admin: bool  #237 (line in Coconut source)
        age: Maybe[int]  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, admin, age,) = _coconut.data_field_getters(3)  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'admin', 'age'))  #237 (line in Coconut source)


@entity(  #240 (line in Coconut source)
    table="users",  #241 (line in Coconut source)
    unique=[("name",),],  #242 (line in Coconut source)
    columns={"age": "years"},  #243 (line in Coconut source)
    sqlTypes={"age": SqlOther("INT2")})  #244 (line in Coconut source)
class User2(_coconut.NamedTuple("User2", [("name", 'Maybe[str]'), ("age", 'Maybe[int]')])):  #246 (line in Coconut source)
    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('name', 'age')  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        name: Maybe[str]  #246 (line in Coconut source)
        age: Maybe[int]  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #246 (line in Coconut source)


def test_changes_of_a_table(on_new_postgres: T.Any) -> None:  #249 (line in Coconut source)
    @do  #250 (line in Coconut source)
    async def changes() -> SqlPersistT[T.Any]:  #251 (line in Coconut source)
        await runMigrationSilent(migrateModels([User0,]))  #252 (line in Coconut source)
        await insert_(User0("Ann", True))  #253 (line in Coconut source)
        first = await runMigrationSilent(migrateModels([User1,]))  #254 (line in Coconut source)
        rows = await selectList(User1, [], [])  #255 (line in Coconut source)
        again = await runMigrationSilent(migrateModels([User1,]))  #256 (line in Coconut source)
        refused = await showMigration(migrateModels([User2,])).__fmap__(list)  #257 (line in Coconut source)
        return pure((first, rows, again, refused))  #258 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(changes, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #250 (line in Coconut source)


    first, rows, again, refused = on_new_postgres(changes())  #260 (line in Coconut source)
    assert first == [  #261 (line in Coconut source)
        'ALTER TABLE "users" ALTER COLUMN "name" DROP NOT NULL',  #262 (line in Coconut source)
        'ALTER TABLE "users" ALTER COLUMN "admin" SET DEFAULT true',  #263 (line in Coconut source)
        'ALTER TABLE "users" ADD COLUMN "age" INT8 NULL',  #264 (line in Coconut source)
        'ALTER TABLE "users" ADD CONSTRAINT "unique_name" UNIQUE("name")']  #265 (line in Coconut source)
    assert rows == [Entity(Key(User1, 1), User1(Just("Ann"), True, nothing)),]  #267 (line in Coconut source)
    assert again == []  #268 (line in Coconut source)
    assert refused == [  #269 (line in Coconut source)
        'ALTER TABLE "users" ADD COLUMN "years" INT2 NULL;',  #270 (line in Coconut source)
        'ALTER TABLE "users" DROP COLUMN "admin";',  #271 (line in Coconut source)
        'ALTER TABLE "users" DROP COLUMN "age";']  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changes_of_a_table)  #249 (line in Coconut source)


@entity(table="users")  #276 (line in Coconut source)
class User(_coconut.NamedTuple("User", [("name", 'str'), ("title", 'Maybe[str]')])):  #277 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ('name', 'title')  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        name: str  #277 (line in Coconut source)
        title: Maybe[str]  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, title,) = _coconut.data_field_getters(2)  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'title'))  #277 (line in Coconut source)


@entity(  #280 (line in Coconut source)
    table="passwords",  #281 (line in Coconut source)
    unique={"unique_user_id": ("userId",)},  #282 (line in Coconut source)
    onDelete={"userId": Cascade()},  #283 (line in Coconut source)
    onUpdate={"userId": SetNull()})  #284 (line in Coconut source)
class Password(_coconut.NamedTuple("Password", [("passwordHash", 'str'), ("userId", 'Maybe[Key[User]]')])):  #286 (line in Coconut source)
    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ('passwordHash', 'userId')  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        passwordHash: str  #286 (line in Coconut source)
        userId: Maybe[Key[User]]  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passwordHash, userId,) = _coconut.data_field_getters(2)  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passwordHash', 'userId'))  #286 (line in Coconut source)


@entity(table="admin_users", primary=["userId",], unique=[("promotedByUserId",),])  #289 (line in Coconut source)
class AdminUser(_coconut.NamedTuple("AdminUser", [("userId", 'Key[User]'), ("promotedByUserId", 'Key[User]')])):  #290 (line in Coconut source)
    __slots__ = ()  #290 (line in Coconut source)
    _coconut_is_data = True  #290 (line in Coconut source)
    __match_args__ = ('userId', 'promotedByUserId')  #290 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #290 (line in Coconut source)
    def __eq__(self, other):  #290 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #290 (line in Coconut source)
    def __hash__(self):  #290 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #290 (line in Coconut source)
    if not TYPE_CHECKING:  #290 (line in Coconut source)
        userId: Key[User]  #290 (line in Coconut source)
        promotedByUserId: Key[User]  #290 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #290 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #290 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #290 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #290 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #290 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (userId, promotedByUserId,) = _coconut.data_field_getters(2)  #290 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #290 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('userId', 'promotedByUserId'))  #290 (line in Coconut source)


@entity(idType=str)  #293 (line in Coconut source)
class Named(_coconut.NamedTuple("Named", [("note", 'str')])):  #294 (line in Coconut source)
    __slots__ = ()  #294 (line in Coconut source)
    _coconut_is_data = True  #294 (line in Coconut source)
    __match_args__ = ('note',)  #294 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #294 (line in Coconut source)
    def __eq__(self, other):  #294 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #294 (line in Coconut source)
    def __hash__(self):  #294 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #294 (line in Coconut source)
    if not TYPE_CHECKING:  #294 (line in Coconut source)
        note: str  #294 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #294 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #294 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #294 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #294 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #294 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (note,) = _coconut.data_field_getters(1)  #294 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #294 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('note',))  #294 (line in Coconut source)


@entity(table="child")  #297 (line in Coconut source)
class Child0(_coconut.collections.namedtuple("Child0", ())):  #298 (line in Coconut source)
    __slots__ = ()  #298 (line in Coconut source)
    _coconut_is_data = True  #298 (line in Coconut source)
    __match_args__ = ()  #298 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #298 (line in Coconut source)
    def __eq__(self, other):  #298 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #298 (line in Coconut source)
    def __hash__(self):  #298 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #298 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #298 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #298 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #298 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #298 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #298 (line in Coconut source)



@entity(table="child")  #301 (line in Coconut source)
class Child1(_coconut.NamedTuple("Child1", [("parentId", 'Key[Named]')])):  #302 (line in Coconut source)
    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ('parentId',)  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        parentId: Key[Named]  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parentId,) = _coconut.data_field_getters(1)  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parentId',))  #302 (line in Coconut source)


MADE_BY_HAND = [  #305 (line in Coconut source)
    "CREATE TABLE users(id int8 primary key, name text not null, title text)",  #306 (line in Coconut source)
    "CREATE TABLE passwords(id int8 primary key, password_hash text not null, "  #307 (line in Coconut source)
    + "user_id int8 references users(id) on delete cascade on update set null)",  #308 (line in Coconut source)
    "ALTER TABLE passwords ADD CONSTRAINT unique_user_id UNIQUE(user_id)",  #309 (line in Coconut source)
    "ALTER TABLE passwords ADD CONSTRAINT duplicate_fkey FOREIGN KEY (user_id) REFERENCES users(id)",  #310 (line in Coconut source)
    "CREATE TABLE admin_users(user_id int8 not null references users(id) primary key, "  #311 (line in Coconut source)
    + "promoted_by_user_id int8 not null references users(id))",  #312 (line in Coconut source)
    "ALTER TABLE admin_users ADD CONSTRAINT unique_promoted_by_user_id UNIQUE(promoted_by_user_id)",  #313 (line in Coconut source)
    "CREATE TABLE named(id text primary key, note text not null)",  #314 (line in Coconut source)
    "CREATE TABLE child(id int8 primary key)",  #315 (line in Coconut source)
    "CREATE TABLE ignored(id int8 primary key)"]  #316 (line in Coconut source)
MODELS = [AdminUser, Password, User, Named]  #318 (line in Coconut source)


def by_hand() -> SqlPersistT[T.Any]:  #321 (line in Coconut source)
    return reduce(  #321 (line in Coconut source)
        (seqM), [rawExecute(sql, []) for sql in MADE_BY_HAND])  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(by_hand)  #321 (line in Coconut source)


def test_tables_made_by_hand(on_new_postgres: T.Any) -> None:  #326 (line in Coconut source)
    models = migrateModels([*MODELS, Child0])  #327 (line in Coconut source)
    assert on_new_postgres((seqM)(by_hand(), showMigration(models))) == []  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tables_made_by_hand)  #326 (line in Coconut source)


def test_new_tables(on_new_postgres: T.Any) -> None:  #331 (line in Coconut source)
    models = migrateModels([*MODELS, Child1])  #332 (line in Coconut source)
    first = runMigrationSilent(models)  #333 (line in Coconut source)
    assert on_new_postgres((seqM)(first, runMigrationSilent(models))) == []  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_new_tables)  #331 (line in Coconut source)


def test_new_reference(on_new_postgres: T.Any) -> None:  #337 (line in Coconut source)
    assert on_new_postgres((seqM)(by_hand(), runMigrationSilent(migrateModels([Child1, Named])))) == [  #338 (line in Coconut source)
        'ALTER TABLE "child" ADD COLUMN "parent_id" VARCHAR NOT NULL',  #339 (line in Coconut source)
        'ALTER TABLE "child" ADD CONSTRAINT "child_parent_id_fkey" FOREIGN KEY("parent_id") REFERENCES "named"("id")']  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_new_reference)  #337 (line in Coconut source)


def test_tables_later_in_the_search_path(on_new_postgres: T.Any) -> None:  #344 (line in Coconut source)
    models = runMigrationSilent(migrateModels([User,]))  #345 (line in Coconut source)
    names = lambda schema: rawSql(str, f"SELECT name FROM {schema}.users", [])  #346 (line in Coconut source)

    @do  #348 (line in Coconut source)
    async def both() -> SqlPersistT[T.Any]:  #349 (line in Coconut source)
        await rawExecute("CREATE SCHEMA migration_other", [])  #350 (line in Coconut source)
        await rawExecute("CREATE SCHEMA migration_target", [])  #351 (line in Coconut source)
        await rawExecute("SET LOCAL search_path TO migration_other", [])  #352 (line in Coconut source)
        await models  #353 (line in Coconut source)
        await insert_(User("original", nothing))  #354 (line in Coconut source)
        await rawExecute(  #355 (line in Coconut source)
            "SET LOCAL search_path TO migration_target, migration_other", [])  #356 (line in Coconut source)
        await models  #358 (line in Coconut source)
        await insert_(User("new", nothing))  #359 (line in Coconut source)
        target = await names("migration_target")  #360 (line in Coconut source)
        other = await names("migration_other")  #361 (line in Coconut source)
        again = await models  #362 (line in Coconut source)
        return pure((target, other, again))  #363 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #348 (line in Coconut source)


    assert on_new_postgres(both()) == (["new",], ["original",], [])  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tables_later_in_the_search_path)  #344 (line in Coconut source)


@entity(  #368 (line in Coconut source)
    table="places",  #369 (line in Coconut source)
    sqlTypes={"a": SqlOther("bigint"), "code": SqlOther("us_postal_code")})  #370 (line in Coconut source)
class Place1(_coconut.NamedTuple("Place1", [("a", 'int'), ("b", 'str'), ("code", 'str')])):  #372 (line in Coconut source)
    __slots__ = ()  #372 (line in Coconut source)
    _coconut_is_data = True  #372 (line in Coconut source)
    __match_args__ = ('a', 'b', 'code')  #372 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #372 (line in Coconut source)
    def __eq__(self, other):  #372 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #372 (line in Coconut source)
    def __hash__(self):  #372 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        a: int  #372 (line in Coconut source)
        b: str  #372 (line in Coconut source)
        code: str  #372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #372 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #372 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, code,) = _coconut.data_field_getters(3)  #372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #372 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'code'))  #372 (line in Coconut source)


@entity(  #375 (line in Coconut source)
    table="places", sqlTypes={"a": SqlOther("int8"), "code": SqlOther("us_postal_code")})  #376 (line in Coconut source)
class Place2(_coconut.NamedTuple("Place2", [("a", 'int'), ("b", 'str'), ("code", 'str')])):  #378 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('a', 'b', 'code')  #378 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        a: int  #378 (line in Coconut source)
        b: str  #378 (line in Coconut source)
        code: str  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, code,) = _coconut.data_field_getters(3)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'code'))  #378 (line in Coconut source)


def test_types_with_several_names(on_new_postgres: T.Any) -> None:  #381 (line in Coconut source)
    domain = rawExecute(  #382 (line in Coconut source)
        r"CREATE DOMAIN us_postal_code AS TEXT CHECK(VALUE ~ '^\d{5}$')", [])  #383 (line in Coconut source)
    first = runMigrationSilent(migrateModels([Place1,]))  #385 (line in Coconut source)
    second = runMigrationSilent(migrateModels([Place2,]))  #386 (line in Coconut source)
    assert on_new_postgres((seqM)((seqM)(domain, first), second)) == []  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types_with_several_names)  #381 (line in Coconut source)


@entity(idType=UUID, defaults={"Id": "gen_random_uuid()"})  #390 (line in Coconut source)
class WithUUID(_coconut.NamedTuple("WithUUID", [("name", 'str')])):  #391 (line in Coconut source)
    __slots__ = ()  #391 (line in Coconut source)
    _coconut_is_data = True  #391 (line in Coconut source)
    __match_args__ = ('name',)  #391 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #391 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #391 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #391 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #391 (line in Coconut source)
    def __eq__(self, other):  #391 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #391 (line in Coconut source)
    def __hash__(self):  #391 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #391 (line in Coconut source)
    if not TYPE_CHECKING:  #391 (line in Coconut source)
        name: str  #391 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #391 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #391 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #391 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #391 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #391 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #391 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #391 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #391 (line in Coconut source)


def test_uuid_keys(on_new_postgres: T.Any) -> None:  #394 (line in Coconut source)
    @do  #395 (line in Coconut source)
    async def stored() -> SqlPersistT[T.Any]:  #396 (line in Coconut source)
        await runMigrationSilent(migrateModels([WithUUID,]))  #397 (line in Coconut source)
        again = await runMigrationSilent(migrateModels([WithUUID,]))  #398 (line in Coconut source)
        key = await insert(WithUUID("Matt"))  #399 (line in Coconut source)
        found = await get(key)  #400 (line in Coconut source)
        return pure((again, key, found))  #401 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(stored, None, lambda: {"SqlPersistT": lambda: SqlPersistT, "T": lambda: T})  #395 (line in Coconut source)


    again, key, found = on_new_postgres(stored())  #403 (line in Coconut source)
    assert again == []  #404 (line in Coconut source)
    assert (isinstance)(key.unKey, UUID)  #405 (line in Coconut source)
    assert found == Just(WithUUID("Matt"))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_uuid_keys)  #394 (line in Coconut source)


def test_mockMigration(capsys: T.Any) -> None:  #409 (line in Coconut source)
    unIO(mockMigration(migrateModels([Item,])))  #410 (line in Coconut source)
    assert capsys.readouterr().out.startswith('CREATe TABLE "item"(')  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mockMigration)  #409 (line in Coconut source)


def test_extensions(on_new_postgres: T.Any) -> None:  #414 (line in Coconut source)
    on_new_postgres(runMigrationSilent(migrateEnableExtension("plpgsql")))  #415 (line in Coconut source)
    assert (  #416 (line in Coconut source)
        (isinstance)(  #420 (line in Coconut source)
        raised(lambda: on_new_postgres(  #417 (line in Coconut source)
            runMigrationSilent(migrateEnableExtension("no_such_extension")))),  #418 (line in Coconut source)
        Exception))  #420 (line in Coconut source)


# Settings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_extensions)  #414 (line in Coconut source)


def test_PostgresConf() -> None:  #427 (line in Coconut source)
    found = eitherDecode(  #428 (line in Coconut source)
        PostgresConf,  #429 (line in Coconut source)
        '{"host": "localhost", "port": 5432, "user": "ann", "password": "it\'s", "database": "shop", "poolsize": 5}')  #430 (line in Coconut source)
    assert (isinstance)(found, Right)  #432 (line in Coconut source)
    assert found.x.pgPoolSize == 5, TYPE_CHECKING or _coconut_assert_msg('found.x.pgPoolSize == 5', 'found.x.pgPoolSize', found.x.pgPoolSize)  #433 (line in Coconut source)
    assert found.x.pgConnStr == r"host='localhost' port='5432' user='ann' password='it\'s' dbname='shop'", TYPE_CHECKING or _coconut_assert_msg('found.x.pgConnStr == r"host=\'localhost\' port=\'5432\' user=\'ann\' password=\'it\\\'s\' dbname=\'shop\'"', 'found.x.pgConnStr',  #434 (line in Coconut source)
        found.x.pgConnStr)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_PostgresConf)  #427 (line in Coconut source)


def test_pools() -> None:  #440 (line in Coconut source)
    if not can_run:  #441 (line in Coconut source)
        pytest.skip("there's no PostgreSQL server")  #442 (line in Coconut source)
    with PostgresServer() as server:  #443 (line in Coconut source)
        pool = unIO(createPostgresqlPool(server.connstr, 2))  #444 (line in Coconut source)
        run = lambda action: unIO(runSqlPool(action, pool))  #445 (line in Coconut source)
        run((seqM)(runMigrationSilent(migrateModels([Item,])), insert_(item1)))  #446 (line in Coconut source)
        failing = (seqM)(insert_(item2), rawExecute("not SQL", []))  #447 (line in Coconut source)
        assert raised(lambda: run(failing)) is not None  #448 (line in Coconut source)
        assert [row.entityVal for row in run(selectList(Item, [], []))] == [item1,]  #449 (line in Coconut source)
        # (its thread would go on until the connection has been idle for long enough)
        unIO(destroyAllResources(pool))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pools)  #440 (line in Coconut source)


def test_many_parameters(on_new_postgres: T.Any) -> None:  #454 (line in Coconut source)
    many = [item1._replace(name=f"n{i:05}") for i in range(3000)]  #455 (line in Coconut source)
    assert after(on_new_postgres, insertMany_(many)) == many  #456 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_parameters)  #454 (line in Coconut source)
