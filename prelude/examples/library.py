#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1c4a54a

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/examples/library.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A library's catalog and loans, in an SQLite database: tables from data types
(Database.Persist), queries whose joins and aggregates are checked before
they're run (Database.Esqueleto), and commands (Options.Applicative).

    python -m prelude.examples.library library.db add "Emma" "Jane Austen"
    python -m prelude.examples.library library.db lend "Emma" Ann
    python -m prelude.examples.library library.db books
    python -m prelude.examples.library library.db late
    python -m prelude.examples.library library.db return "Emma"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude import *  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #16 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #16 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U2a_U3e  #16 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #16 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #16 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #17 (line in Coconut source)
import prelude.Database.Esqueleto as E  #18 (line in Coconut source)
from prelude.Database.Esqueleto import Key  #19 (line in Coconut source)
from prelude.Database.Esqueleto import SqlPersistT  #19 (line in Coconut source)
from prelude.Database.Esqueleto import SqlQuery  #19 (line in Coconut source)
from prelude.Database.Esqueleto import asc  #19 (line in Coconut source)
from prelude.Database.Esqueleto import entity  #19 (line in Coconut source)
from prelude.Database.Esqueleto import entityFields  #19 (line in Coconut source)
from prelude.Database.Esqueleto import from_  #19 (line in Coconut source)
from prelude.Database.Esqueleto import getBy  #19 (line in Coconut source)
from prelude.Database.Esqueleto import groupBy  #19 (line in Coconut source)
from prelude.Database.Esqueleto import insert_  #19 (line in Coconut source)
from prelude.Database.Esqueleto import insertUnique_  #19 (line in Coconut source)
from prelude.Database.Esqueleto import leftJoin  #19 (line in Coconut source)
from prelude.Database.Esqueleto import max_  #19 (line in Coconut source)
from prelude.Database.Esqueleto import migrateModels  #19 (line in Coconut source)
from prelude.Database.Esqueleto import on  #19 (line in Coconut source)
from prelude.Database.Esqueleto import orderBy  #19 (line in Coconut source)
from prelude.Database.Esqueleto import runMigrationSilent  #19 (line in Coconut source)
from prelude.Database.Esqueleto import select  #19 (line in Coconut source)
from prelude.Database.Esqueleto import set_  #19 (line in Coconut source)
from prelude.Database.Esqueleto import table  #19 (line in Coconut source)
from prelude.Database.Esqueleto import unique  #19 (line in Coconut source)
from prelude.Database.Esqueleto import upsert  #19 (line in Coconut source)
from prelude.Database.Esqueleto import where_  #19 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3d_U3d_U2e  #44 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3c_U2e  #44 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U26_U26_U2e  #44 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3d_U2e  #44 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #45 (line in Coconut source)
from prelude.Data.Time import Day  #46 (line in Coconut source)
from prelude.Data.Time import addDays  #46 (line in Coconut source)
from prelude.Data.Time import getCurrentTime  #46 (line in Coconut source)
from prelude.Options.Applicative import Parser  #47 (line in Coconut source)
from prelude.Options.Applicative import command  #47 (line in Coconut source)
from prelude.Options.Applicative import execParser  #47 (line in Coconut source)
from prelude.Options.Applicative import helper  #47 (line in Coconut source)
from prelude.Options.Applicative import hsubparser  #47 (line in Coconut source)
from prelude.Options.Applicative import info  #47 (line in Coconut source)
from prelude.Options.Applicative import metavar  #47 (line in Coconut source)
from prelude.Options.Applicative import progDesc  #47 (line in Coconut source)
from prelude.Options.Applicative import strArgument  #47 (line in Coconut source)
from prelude.System.Exit import die  #58 (line in Coconut source)


# Tables:


@entity(unique=[("title",),])  #64 (line in Coconut source)
class Book(_coconut.typing.NamedTuple("Book", [("title", 'str'), ("author", 'str')])):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('title', 'author')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        title: str  #65 (line in Coconut source)
        author: str  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, author,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'author'))  #65 (line in Coconut source)


@entity(unique=[("name",),])  #68 (line in Coconut source)
class Member(_coconut.typing.NamedTuple("Member", [("name", 'str')])):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('name',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        name: str  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #69 (line in Coconut source)


class Loan(_coconut.typing.NamedTuple("Loan", [("book", 'Key[Book]'), ("member", 'Key[Member]'), ("due", 'Day'), ("returned", 'bool')])):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('book', 'member', 'due', 'returned')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        book: Key[Book]  #72 (line in Coconut source)
        member: Key[Member]  #72 (line in Coconut source)
        due: Day  #72 (line in Coconut source)
        returned: bool  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (book, member, due, returned,) = _coconut.data_field_getters(4)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    def __new__(cls, book: Key[Book], member: Key[Member], due: Day, returned: bool=False):  #72 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (book, member, due, returned))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #72 (line in Coconut source)
        _field_defaults = {"returned": __new__.__defaults__[0]}  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('book', 'member', 'due', 'returned'))  #72 (line in Coconut source)


L = entityFields(Loan)  #75 (line in Coconut source)


# What can be done:


@do  #81 (line in Coconut source)
async def lend(title: str, name: str, due: Day) -> SqlPersistT[Either[str, Unit]]:  #82 (line in Coconut source)
    book = await getBy(unique(Book, title=title))  #83 (line in Coconut source)
    out = await select(loans_of(title))  #84 (line in Coconut source)
    _coconut_case_match_to_0 = book  #85 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #86 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #86 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #86 (line in Coconut source)
            _coconut_case_match_check_0 = True  #86 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #86 (line in Coconut source)
        return pure(Left(f"there's no book called {title}"))  #87 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #88 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #88 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #88 (line in Coconut source)
                _coconut_case_match_check_0 = True  #88 (line in Coconut source)
        if _coconut_case_match_check_0 and not (out):  #88 (line in Coconut source)
            _coconut_case_match_check_0 = False  #88 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                assert out  #88 (line in Coconut source)
            return pure(Left(f"{title} is already lent to {out[0]}"))  #89 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #90 (line in Coconut source)
        if TYPE_CHECKING:  #90 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #90 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_sentinel  #90 (line in Coconut source)
            found = _coconut_sentinel  #90 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #90 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #90 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_2[0]  #90 (line in Coconut source)
                _coconut_case_match_check_0 = True  #90 (line in Coconut source)
        if _coconut_case_match_check_0:  #90 (line in Coconut source)
            found = _coconut_match_set_name_found  #90 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #90 (line in Coconut source)
            member = await upsert(Member(name), [])  #91 (line in Coconut source)
            return (_coconut_op_U3e_U3e_U3e)(insert_(Loan(found.entityKey, member.entityKey, due)), pure(Right(())))  #92 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #85 (line in Coconut source)
        if TYPE_CHECKING:  #85 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #85 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #85 (line in Coconut source)
                _coconut.match_already_handled()  #85 (line in Coconut source)
            else:  #85 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #85 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #85 (line in Coconut source)
            try: assert not _coconut.isinstance(book, (_coconut.unhandled_data_type(Nothing, 0)[0] or Nothing, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #85 (line in Coconut source)
            finally: pass  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lend)  #81 (line in Coconut source)


@do  #95 (line in Coconut source)
async def loans_of(title: str) -> SqlQuery[T.Any]:  #96 (line in Coconut source)
    """The names of who has a book."""  #97 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        _coconut_match_check_0 = False  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_match_set_name_loan = _coconut_sentinel  #98 (line in Coconut source)
            _coconut_match_set_name_book = _coconut_sentinel  #98 (line in Coconut source)
            loan = _coconut_sentinel  #98 (line in Coconut source)
            book = _coconut_sentinel  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if _coconut_match_args_len == 1:  #98 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #98 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #98 (line in Coconut source)
                _coconut_match_set_name_loan = _coconut_match_temp_3[0]  #98 (line in Coconut source)
                _coconut_match_set_name_book = _coconut_match_temp_3[1]  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_0 = True  #98 (line in Coconut source)
        if _coconut_match_check_0:  #98 (line in Coconut source)
            loan = _coconut_match_set_name_loan  #98 (line in Coconut source)
            book = _coconut_match_set_name_book  #98 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #98 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`E.innerJoin` table(Book) `on` (def ((loan, book)) => loan.book ==. book.Id)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
        if _coconut_match_check_0 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('`E.innerJoin` table(Book) `on` (def ((loan, book)) => loan.book ==. book.Id)', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(loan.book, book.Id)  #100 (line in Coconut source)

    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        _coconut_match_check_1 = False  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_match_set_name_loan = _coconut_sentinel  #98 (line in Coconut source)
            _coconut_match_set_name_member = _coconut_sentinel  #98 (line in Coconut source)
            loan = _coconut_sentinel  #98 (line in Coconut source)
            member = _coconut_sentinel  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if _coconut_match_args_len == 1:  #98 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #98 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 3):  #98 (line in Coconut source)
                _coconut_match_set_name_loan = _coconut_match_temp_4[0]  #98 (line in Coconut source)
                _coconut_match_set_name_member = _coconut_match_temp_4[2]  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_1 = True  #98 (line in Coconut source)
        if _coconut_match_check_1:  #98 (line in Coconut source)
            loan = _coconut_match_set_name_loan  #98 (line in Coconut source)
            member = _coconut_match_set_name_member  #98 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #98 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`E.innerJoin` table(Member) `on` (def ((loan, _, member)) => loan.member ==. member.Id)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
        if _coconut_match_check_1 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('`E.innerJoin` table(Member) `on` (def ((loan, _, member)) => loan.member ==. member.Id)', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(loan.member, member.Id)  #101 (line in Coconut source)

    loan, book, member = await from_(  #98 (line in Coconut source)
        (on)((E.innerJoin)(  #101 (line in Coconut source)
        (on)((E.innerJoin)(  #100 (line in Coconut source)
        table(Loan),  #99 (line in Coconut source)
        table(Book)), (_coconut_lambda_0)),  #100 (line in Coconut source)
        table(Member)), (_coconut_lambda_1)))  #101 (line in Coconut source)
    await where_((_coconut_op_U3d_U3d_U2e)(book.title, title), (_coconut_op_U3d_U3d_U2e)(loan.returned, False))  #103 (line in Coconut source)
    return pure(member.name)  #104 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(loans_of)  #95 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def give_back(title: str) -> SqlPersistT[int]:  #107 (line in Coconut source)
    """How many loans of a book ended: 1, unless it wasn't lent."""  #108 (line in Coconut source)
    return _coconut_tail_call_of(E.updateCount)(Loan, lambda loan: (_coconut_op_U3e_U3e_U3e)(set_(loan, [(_coconut_op_U3d_U2e)(L.returned, True),]), where_((_coconut_op_U3d_U3d_U2e)(  #109 (line in Coconut source)
        loan.returned, False), (E.in_)(loan.book, from_(Book).__bind__(lambda b: (_coconut_op_U3e_U3e_U3e)(where_((_coconut_op_U3d_U3d_U2e)(b.title, title)), pure(b.Id)))))))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(give_back)  #107 (line in Coconut source)


@do  #114 (line in Coconut source)
async def books() -> SqlQuery[T.Any]:  #115 (line in Coconut source)
    """Every book, how many times it was lent, and when it's due if it's out."""  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #117 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        _coconut_match_check_2 = False  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_match_set_name_book = _coconut_sentinel  #117 (line in Coconut source)
            _coconut_match_set_name_loan = _coconut_sentinel  #117 (line in Coconut source)
            book = _coconut_sentinel  #117 (line in Coconut source)
            loan = _coconut_sentinel  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        if _coconut_match_args_len == 1:  #117 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #117 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #117 (line in Coconut source)
                _coconut_match_set_name_book = _coconut_match_temp_5[0]  #117 (line in Coconut source)
                _coconut_match_set_name_loan = _coconut_match_temp_5[1]  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_2 = True  #117 (line in Coconut source)
        if _coconut_match_check_2:  #117 (line in Coconut source)
            book = _coconut_match_set_name_book  #117 (line in Coconut source)
            loan = _coconut_match_set_name_loan  #117 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #117 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'book, loan = await from_(table(Book) `leftJoin` table(Loan) `on` (def ((book, loan)) => book.Id ==. loan.book))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)
        if _coconut_match_check_2 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('book, loan = await from_(table(Book) `leftJoin` table(Loan) `on` (def ((book, loan)) => book.Id ==. loan.book))', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(book.Id, loan.book)  #117 (line in Coconut source)

    book, loan = await from_((on)((leftJoin)(table(Book), table(Loan)), (_coconut_lambda_2)))  #117 (line in Coconut source)
    await groupBy(book.Id)  #118 (line in Coconut source)
    await orderBy([asc(book.title),])  #119 (line in Coconut source)
    return pure(  #120 (line in Coconut source)
        (book.title, book.author, E.count(loan.Id), max_(E.case_([((_coconut_op_U3d_U3d_U2e)(loan.returned, False), loan.due),], None))))  #121 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(books)  #114 (line in Coconut source)


@do  #125 (line in Coconut source)
async def late(today: Day) -> SqlQuery[T.Any]:  #126 (line in Coconut source)
    """Who has books that were due before today, and which."""  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #128 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        _coconut_match_check_3 = False  #128 (line in Coconut source)
        if TYPE_CHECKING:  #128 (line in Coconut source)
            _coconut_match_set_name_loan = _coconut_sentinel  #128 (line in Coconut source)
            _coconut_match_set_name_book = _coconut_sentinel  #128 (line in Coconut source)
            loan = _coconut_sentinel  #128 (line in Coconut source)
            book = _coconut_sentinel  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        if _coconut_match_args_len == 1:  #128 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #128 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #128 (line in Coconut source)
                _coconut_match_set_name_loan = _coconut_match_temp_6[0]  #128 (line in Coconut source)
                _coconut_match_set_name_book = _coconut_match_temp_6[1]  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_3 = True  #128 (line in Coconut source)
        if _coconut_match_check_3:  #128 (line in Coconut source)
            loan = _coconut_match_set_name_loan  #128 (line in Coconut source)
            book = _coconut_match_set_name_book  #128 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #128 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`E.innerJoin` table(Book) `on` (def ((loan, book)) => loan.book ==. book.Id)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)
        if _coconut_match_check_3 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('`E.innerJoin` table(Book) `on` (def ((loan, book)) => loan.book ==. book.Id)', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(loan.book, book.Id)  #130 (line in Coconut source)

    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #128 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        _coconut_match_check_4 = False  #128 (line in Coconut source)
        if TYPE_CHECKING:  #128 (line in Coconut source)
            _coconut_match_set_name_loan = _coconut_sentinel  #128 (line in Coconut source)
            _coconut_match_set_name_member = _coconut_sentinel  #128 (line in Coconut source)
            loan = _coconut_sentinel  #128 (line in Coconut source)
            member = _coconut_sentinel  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        if _coconut_match_args_len == 1:  #128 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #128 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 3):  #128 (line in Coconut source)
                _coconut_match_set_name_loan = _coconut_match_temp_7[0]  #128 (line in Coconut source)
                _coconut_match_set_name_member = _coconut_match_temp_7[2]  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_4 = True  #128 (line in Coconut source)
        if _coconut_match_check_4:  #128 (line in Coconut source)
            loan = _coconut_match_set_name_loan  #128 (line in Coconut source)
            member = _coconut_match_set_name_member  #128 (line in Coconut source)
        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #128 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`E.innerJoin` table(Member) `on` (def ((loan, _, member)) => loan.member ==. member.Id)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)
        if _coconut_match_check_4 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('`E.innerJoin` table(Member) `on` (def ((loan, _, member)) => loan.member ==. member.Id)', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(loan.member, member.Id)  #131 (line in Coconut source)

    loan, book, member = await from_(  #128 (line in Coconut source)
        (on)((E.innerJoin)(  #131 (line in Coconut source)
        (on)((E.innerJoin)(  #130 (line in Coconut source)
        table(Loan),  #129 (line in Coconut source)
        table(Book)), (_coconut_lambda_3)),  #130 (line in Coconut source)
        table(Member)), (_coconut_lambda_4)))  #131 (line in Coconut source)
    await where_((_coconut_op_U26_U26_U2e)(((_coconut_op_U3d_U3d_U2e)(loan.returned, False)), ((_coconut_op_U3c_U2e)(loan.due, today))))  #133 (line in Coconut source)
    await orderBy([asc(loan.due), asc(member.name)])  #134 (line in Coconut source)
    return pure((member.name, book.title, loan.due))  #135 (line in Coconut source)


# Commands:


#: What a command does on some day: the lines to write, or what's wrong.

if not TYPE_CHECKING: _coconut_lazy_annotate_def(late)  #125 (line in Coconut source)


if TYPE_CHECKING:  #142 (line in Coconut source)
    Command = _coconut.TypeAliasType("Command", '_coconut.typing.Callable[[Day], SqlPersistT[Either[str, T.List[str]]]]')  # type: _coconut.typing.TypeAlias  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    Command = _coconut_type_alias('Command', '_coconut.typing.Callable[[Day], SqlPersistT[Either[str, T.List[str]]]]', _coconut.globals())  #142 (line in Coconut source)



def add(title: str, author: str) -> Command:  #145 (line in Coconut source)
    return lambda today: insertUnique_(Book(title, author)).__fmap__(  #146 (line in Coconut source)
        _coconut_partial(maybe, Left(f"there's already a book called {title}"), const(Right([]))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #145 (line in Coconut source)


def lend_for_weeks(title: str, name: str) -> Command:  #151 (line in Coconut source)
    return lambda today: lend(title, name, addDays(21, today)).__fmap__(  #152 (line in Coconut source)
        _coconut_partial(either, Left, const(Right([f"due {show(addDays(21, today))}",]))))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lend_for_weeks)  #151 (line in Coconut source)


def return_book(title: str) -> Command:  #157 (line in Coconut source)
    return lambda today: give_back(title).__fmap__(lambda n: Right([]) if n else Left(f"{title} isn't lent to anyone"))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(return_book)  #157 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def list_books(today: Day) -> SqlPersistT[Either[str, T.List[str]]]:  #161 (line in Coconut source)
    return _coconut_tail_call_of(select(books()).__fmap__)(lambda rows: Right([  #162 (line in Coconut source)
        f"{title} ({author}), lent {n} times{maybe('', lambda due: f', due {show(due)}', due)}"  #163 (line in Coconut source)
        for title, author, n, due in rows]))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_books)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def list_late(today: Day) -> SqlPersistT[Either[str, T.List[str]]]:  #168 (line in Coconut source)
    return _coconut_tail_call_of(select(late(today)).__fmap__)(lambda rows: Right([f"{name}: {title}, due {show(due)}" for name, title, due in rows]))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_late)  #168 (line in Coconut source)


title_arg, author_arg, name_arg = (  #172 (line in Coconut source)
    strArgument(metavar("TITLE")), strArgument(metavar("AUTHOR")), strArgument(metavar("NAME")))  #173 (line in Coconut source)

commands: Parser = hsubparser(mconcat([command(name, info(parser, progDesc(what))) for name, parser, what in [  #176 (line in Coconut source)
    ("add", (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(add), title_arg), author_arg), "Add a book"),  #177 (line in Coconut source)
    ("lend", (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(lend_for_weeks), title_arg), name_arg), "Lend a book to someone for three weeks"),  #178 (line in Coconut source)
    ("return", (_coconut_op_U3c_U24_U3e)(return_book, title_arg), "Take back a book"),  #179 (line in Coconut source)
    ("books", pure(list_books), "List every book"),  #180 (line in Coconut source)
    ("late", pure(list_late), "List who has books that they should have returned")]]))  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)


@do  #185 (line in Coconut source)
async def run(path: str, what: Command) -> IO[Unit]:  #186 (line in Coconut source)
    now = await getCurrentTime  #187 (line in Coconut source)
    result = await runSqlite(path, (_coconut_op_U3e_U3e_U3e)(runMigrationSilent(migrateModels([Book, Member, Loan])), what(now.utctDay)))  #188 (line in Coconut source)
    return either(die, _coconut_partial(mapM_, putStrLn), result)  #189 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #185 (line in Coconut source)


arguments: Parser = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(run), strArgument(metavar("DATABASE"))), commands)  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)

main: IO[Unit] = (_coconut_op_U3e_U3e_U3e_U3d)(execParser(info((_coconut_op_U3c_U2a_U2a_U3e)(arguments, helper), progDesc("Keep a library's catalog and loans"))), ident)  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


if __name__ == "__main__":  #197 (line in Coconut source)
    unsafePerformIO(main)  #198 (line in Coconut source)
