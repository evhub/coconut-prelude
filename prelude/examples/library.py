#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7bd2e875

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #16 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #16 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U2a_U3e  #16 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #16 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #16 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #23 (line in Coconut source)
import prelude.Database.Esqueleto as E  #24 (line in Coconut source)
from prelude.Database.Esqueleto import Key  #25 (line in Coconut source)
from prelude.Database.Esqueleto import SqlPersistT  #25 (line in Coconut source)
from prelude.Database.Esqueleto import SqlQuery  #25 (line in Coconut source)
from prelude.Database.Esqueleto import asc  #25 (line in Coconut source)
from prelude.Database.Esqueleto import entity  #25 (line in Coconut source)
from prelude.Database.Esqueleto import entityFields  #25 (line in Coconut source)
from prelude.Database.Esqueleto import from_  #25 (line in Coconut source)
from prelude.Database.Esqueleto import getBy  #25 (line in Coconut source)
from prelude.Database.Esqueleto import groupBy  #25 (line in Coconut source)
from prelude.Database.Esqueleto import insert_  #25 (line in Coconut source)
from prelude.Database.Esqueleto import insertUnique_  #25 (line in Coconut source)
from prelude.Database.Esqueleto import leftJoin  #25 (line in Coconut source)
from prelude.Database.Esqueleto import max_  #25 (line in Coconut source)
from prelude.Database.Esqueleto import migrateModels  #25 (line in Coconut source)
from prelude.Database.Esqueleto import on  #25 (line in Coconut source)
from prelude.Database.Esqueleto import orderBy  #25 (line in Coconut source)
from prelude.Database.Esqueleto import runMigrationSilent  #25 (line in Coconut source)
from prelude.Database.Esqueleto import select  #25 (line in Coconut source)
from prelude.Database.Esqueleto import set_  #25 (line in Coconut source)
from prelude.Database.Esqueleto import table  #25 (line in Coconut source)
from prelude.Database.Esqueleto import unique  #25 (line in Coconut source)
from prelude.Database.Esqueleto import upsert  #25 (line in Coconut source)
from prelude.Database.Esqueleto import where_  #25 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3d_U3d_U2e  #50 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3c_U2e  #50 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U26_U26_U2e  #50 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3d_U2e  #50 (line in Coconut source)
from prelude.Database.Persist.Sqlite import runSqlite  #56 (line in Coconut source)
from prelude.Data.Time import Day  #57 (line in Coconut source)
from prelude.Data.Time import addDays  #57 (line in Coconut source)
from prelude.Data.Time import getCurrentTime  #57 (line in Coconut source)
from prelude.Options.Applicative import Parser  #58 (line in Coconut source)
from prelude.Options.Applicative import command  #58 (line in Coconut source)
from prelude.Options.Applicative import execParser  #58 (line in Coconut source)
from prelude.Options.Applicative import helper  #58 (line in Coconut source)
from prelude.Options.Applicative import hsubparser  #58 (line in Coconut source)
from prelude.Options.Applicative import info  #58 (line in Coconut source)
from prelude.Options.Applicative import metavar  #58 (line in Coconut source)
from prelude.Options.Applicative import progDesc  #58 (line in Coconut source)
from prelude.Options.Applicative import strArgument  #58 (line in Coconut source)
from prelude.System.Exit import die  #69 (line in Coconut source)


# Tables:


@entity(unique=[("title",),])  #75 (line in Coconut source)
class Book(_coconut.NamedTuple("Book", [("title", 'str'), ("author", 'str')])):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('title', 'author')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        title: str  #76 (line in Coconut source)
        author: str  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, author,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'author'))  #76 (line in Coconut source)


@entity(unique=[("name",),])  #79 (line in Coconut source)
class Member(_coconut.NamedTuple("Member", [("name", 'str')])):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('name',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        name: str  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #80 (line in Coconut source)


class Loan(_coconut.NamedTuple("Loan", [("book", 'Key[Book]'), ("member", 'Key[Member]'), ("due", 'Day'), ("returned", 'bool')])):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('book', 'member', 'due', 'returned')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        book: Key[Book]  #83 (line in Coconut source)
        member: Key[Member]  #83 (line in Coconut source)
        due: Day  #83 (line in Coconut source)
        returned: bool  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (book, member, due, returned,) = _coconut.data_field_getters(4)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    def __new__(cls, book: Key[Book], member: Key[Member], due: Day, returned: bool=False):  #83 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (book, member, due, returned))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #83 (line in Coconut source)
        _field_defaults = {"returned": __new__.__defaults__[0]}  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('book', 'member', 'due', 'returned'))  #83 (line in Coconut source)


L = entityFields(Loan)  #86 (line in Coconut source)


# What can be done:


@do  #92 (line in Coconut source)
@_coconut_lazy_annotated  #93 (line in Coconut source)
async def lend(title: str, name: str, due: Day) -> SqlPersistT[Either[str, Unit]]:  #93 (line in Coconut source)
    book = await getBy(unique(Book, title=title))  #94 (line in Coconut source)
    out = await select(loans_of(title))  #95 (line in Coconut source)
    _coconut_case_match_to_0 = book  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #97 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #97 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #97 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #97 (line in Coconut source)
            _coconut_case_match_check_0 = True  #97 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #97 (line in Coconut source)
        return pure(Left(f"there's no book called {title}"))  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #99 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #99 (line in Coconut source)
                _coconut_case_match_check_0 = True  #99 (line in Coconut source)
        if _coconut_case_match_check_0 and not (out):  #99 (line in Coconut source)
            _coconut_case_match_check_0 = False  #99 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                assert out  #99 (line in Coconut source)
            return pure(Left(f"{title} is already lent to {out[0]}"))  #100 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #101 (line in Coconut source)
        if TYPE_CHECKING:  #101 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #101 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #101 (line in Coconut source)
            found = _coconut.unmatched  #101 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_case_match_to_0 or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #101 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #101 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #101 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_2[0]  #101 (line in Coconut source)
                _coconut_case_match_check_0 = True  #101 (line in Coconut source)
        if _coconut_case_match_check_0:  #101 (line in Coconut source)
            found = _coconut_match_set_name_found  #101 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #101 (line in Coconut source)
            member = await upsert(Member(name), [])  #102 (line in Coconut source)
            return (_coconut_op_U3e_U3e_U3e)(insert_(Loan(found.entityKey, member.entityKey, due)), pure(  #103 (line in Coconut source)
                Right(())))  #104 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #96 (line in Coconut source)
                _coconut.match_already_handled()  #96 (line in Coconut source)
            else:  #96 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #96 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #96 (line in Coconut source)
            assert not _coconut.isinstance(book, (_coconut.unhandled_data_type(Nothing, 0)[0] or Nothing, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #96 (line in Coconut source)


@do  #108 (line in Coconut source)
@_coconut_lazy_annotated  #109 (line in Coconut source)
async def loans_of(title: str) -> SqlQuery[T.Any]:  #109 (line in Coconut source)
    """The names of who has a book."""  #110 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #111 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_match_set_name_loan = _coconut.unmatched  #111 (line in Coconut source)
            _coconut_match_set_name_book = _coconut.unmatched  #111 (line in Coconut source)
            loan = _coconut.unmatched  #111 (line in Coconut source)
            book = _coconut.unmatched  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, book))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_args[0]  #111 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, book))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
        _coconut_match_set_name_loan = _coconut_match_temp_3[0]  #111 (line in Coconut source)
        _coconut_match_set_name_book = _coconut_match_temp_3[1]  #111 (line in Coconut source)
        if _coconut_match_kwargs:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, book))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
        loan = _coconut_match_set_name_loan  #111 (line in Coconut source)
        book = _coconut_match_set_name_book  #111 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #111 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((loan, book))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(loan.book, book.Id)  #113 (line in Coconut source)

    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #111 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_match_set_name_loan = _coconut.unmatched  #111 (line in Coconut source)
            _coconut_match_set_name_member = _coconut.unmatched  #111 (line in Coconut source)
            loan = _coconut.unmatched  #111 (line in Coconut source)
            member = _coconut.unmatched  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, _, member))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_args[0]  #111 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3)):  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, _, member))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
        _coconut_match_set_name_loan = _coconut_match_temp_4[0]  #111 (line in Coconut source)
        _coconut_match_set_name_member = _coconut_match_temp_4[2]  #111 (line in Coconut source)
        if _coconut_match_kwargs:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, _, member))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
        loan = _coconut_match_set_name_loan  #111 (line in Coconut source)
        member = _coconut_match_set_name_member  #111 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #111 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((loan, _, member))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(loan.member, member.Id)  #115 (line in Coconut source)

    loan, book, member = await from_(  #111 (line in Coconut source)
        (on)((E.innerJoin)(  #114 (line in Coconut source)
        (on)((E.innerJoin)(  #113 (line in Coconut source)
        table(Loan),  #112 (line in Coconut source)
        table(Book)), (_coconut_lambda_0)),  #113 (line in Coconut source)
        table(Member)), (_coconut_lambda_1)))  #114 (line in Coconut source)
    await where_((_coconut_op_U3d_U3d_U2e)(book.title, title), (_coconut_op_U3d_U3d_U2e)(loan.returned, False))  #118 (line in Coconut source)
    return pure(member.name)  #119 (line in Coconut source)



@_coconut_tco  #122 (line in Coconut source)
def give_back(title: str) -> SqlPersistT[int]:  #122 (line in Coconut source)
    """How many loans of a book ended: 1, unless it wasn't lent."""  #123 (line in Coconut source)
    return _coconut_tail_call_of(E.updateCount)(Loan, lambda loan: (_coconut_op_U3e_U3e_U3e)(set_(loan, [(_coconut_op_U3d_U2e)(L.returned, True),]), where_((_coconut_op_U3d_U3d_U2e)(  #124 (line in Coconut source)
        loan.returned, False),  #125 (line in Coconut source)
        (E.in_)(loan.book, from_(Book).__bind__(  #126 (line in Coconut source)
            lambda b: (_coconut_op_U3e_U3e_U3e)(where_((_coconut_op_U3d_U3d_U2e)(b.title, title)), pure(b.Id)))))))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(give_back)  #122 (line in Coconut source)


@do  #132 (line in Coconut source)
@_coconut_lazy_annotated  #133 (line in Coconut source)
async def books() -> SqlQuery[T.Any]:  #133 (line in Coconut source)
    """Every book, how many times it was lent, and when it's due if it's out."""  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #135 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_match_set_name_book = _coconut.unmatched  #135 (line in Coconut source)
            _coconut_match_set_name_loan = _coconut.unmatched  #135 (line in Coconut source)
            book = _coconut.unmatched  #135 (line in Coconut source)
            loan = _coconut.unmatched  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((book, loan))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_args[0]  #135 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((book, loan))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        _coconut_match_set_name_book = _coconut_match_temp_5[0]  #135 (line in Coconut source)
        _coconut_match_set_name_loan = _coconut_match_temp_5[1]  #135 (line in Coconut source)
        if _coconut_match_kwargs:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((book, loan))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        book = _coconut_match_set_name_book  #135 (line in Coconut source)
        loan = _coconut_match_set_name_loan  #135 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #135 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((book, loan))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(book.Id, loan.book)  #138 (line in Coconut source)

    book, loan = await from_(  #135 (line in Coconut source)
        (on)(  #138 (line in Coconut source)
        (leftJoin)(table(Book), table(Loan)), (_coconut_lambda_2)))  #137 (line in Coconut source)
    await groupBy(book.Id)  #140 (line in Coconut source)
    await orderBy([asc(book.title),])  #141 (line in Coconut source)
    return pure((  #142 (line in Coconut source)
            book.title,  #144 (line in Coconut source)
            book.author,  #145 (line in Coconut source)
            E.count(loan.Id),  #146 (line in Coconut source)
            max_(E.case_([((_coconut_op_U3d_U3d_U2e)(loan.returned, False), loan.due),], None))))  #147 (line in Coconut source)



@do  #152 (line in Coconut source)
@_coconut_lazy_annotated  #153 (line in Coconut source)
async def late(today: Day) -> SqlQuery[T.Any]:  #153 (line in Coconut source)
    """Who has books that were due before today, and which."""  #154 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #155 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            _coconut_match_set_name_loan = _coconut.unmatched  #155 (line in Coconut source)
            _coconut_match_set_name_book = _coconut.unmatched  #155 (line in Coconut source)
            loan = _coconut.unmatched  #155 (line in Coconut source)
            book = _coconut.unmatched  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, book))', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_args[0]  #155 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, book))', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)
        _coconut_match_set_name_loan = _coconut_match_temp_6[0]  #155 (line in Coconut source)
        _coconut_match_set_name_book = _coconut_match_temp_6[1]  #155 (line in Coconut source)
        if _coconut_match_kwargs:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, book))', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)
        loan = _coconut_match_set_name_loan  #155 (line in Coconut source)
        book = _coconut_match_set_name_book  #155 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #155 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((loan, book))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(loan.book, book.Id)  #157 (line in Coconut source)

    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #155 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            _coconut_match_set_name_loan = _coconut.unmatched  #155 (line in Coconut source)
            _coconut_match_set_name_member = _coconut.unmatched  #155 (line in Coconut source)
            loan = _coconut.unmatched  #155 (line in Coconut source)
            member = _coconut.unmatched  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, _, member))', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[0]  #155 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 3)):  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, _, member))', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)
        _coconut_match_set_name_loan = _coconut_match_temp_7[0]  #155 (line in Coconut source)
        _coconut_match_set_name_member = _coconut_match_temp_7[2]  #155 (line in Coconut source)
        if _coconut_match_kwargs:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((loan, _, member))', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)
        loan = _coconut_match_set_name_loan  #155 (line in Coconut source)
        member = _coconut_match_set_name_member  #155 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #155 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((loan, _, member))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3d_U3d_U2e))(loan.member, member.Id)  #159 (line in Coconut source)

    loan, book, member = await from_(  #155 (line in Coconut source)
        (on)((E.innerJoin)(  #158 (line in Coconut source)
        (on)((E.innerJoin)(  #157 (line in Coconut source)
        table(Loan),  #156 (line in Coconut source)
        table(Book)), (_coconut_lambda_3)),  #157 (line in Coconut source)
        table(Member)), (_coconut_lambda_4)))  #158 (line in Coconut source)
    await where_((_coconut_op_U26_U26_U2e)(((_coconut_op_U3d_U3d_U2e)(loan.returned, False)), ((_coconut_op_U3c_U2e)(loan.due, today))))  #162 (line in Coconut source)
    await orderBy([asc(loan.due), asc(member.name)])  #163 (line in Coconut source)
    return pure((member.name, book.title, loan.due))  #164 (line in Coconut source)


# Commands:


#: What a command does on some day: the lines to write, or what's wrong.

if TYPE_CHECKING:  #171 (line in Coconut source)
    Command = _coconut.TypeAliasType("Command", '_coconut.typing.Callable[[Day], SqlPersistT[Either[str, T.List[str]]]]')  # type: _coconut.typing.TypeAlias  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    Command = _coconut_type_alias('Command', '_coconut.typing.Callable[[Day], SqlPersistT[Either[str, T.List[str]]]]', _coconut.globals())  #171 (line in Coconut source)



def add(title: str, author: str) -> Command:  #174 (line in Coconut source)
    return lambda today: insertUnique_(Book(title, author)).__fmap__(  #175 (line in Coconut source)
        _coconut_partial(maybe, Left(f"there's already a book called {title}"), const(Right([]))))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #174 (line in Coconut source)


def lend_for_weeks(title: str, name: str) -> Command:  #180 (line in Coconut source)
    return lambda today: lend(title, name, addDays(21, today)).__fmap__(  #181 (line in Coconut source)
        _coconut_partial(either, Left, const(Right([f"due {show(addDays(21, today))}",]))))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lend_for_weeks)  #180 (line in Coconut source)


def return_book(title: str) -> Command:  #186 (line in Coconut source)
    return lambda today: give_back(title).__fmap__(  #187 (line in Coconut source)
        lambda n: Right([]) if n else Left(f"{title} isn't lent to anyone"))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(return_book)  #186 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def list_books(today: Day) -> SqlPersistT[Either[str, T.List[str]]]:  #192 (line in Coconut source)
    return _coconut_tail_call_of(select(books()).__fmap__)(lambda rows: Right([  #193 (line in Coconut source)
        f"{title} ({author}), lent {n} times{maybe('', lambda due: f', due {show(due)}', due)}"  #194 (line in Coconut source)
        for title, author, n, due in rows]))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_books)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def list_late(today: Day) -> SqlPersistT[Either[str, T.List[str]]]:  #199 (line in Coconut source)
    return _coconut_tail_call_of(select(late(today)).__fmap__)(  #200 (line in Coconut source)
        lambda rows: Right([f"{name}: {title}, due {show(due)}" for name, title, due in rows]))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_late)  #199 (line in Coconut source)


title_arg, author_arg, name_arg = (  #205 (line in Coconut source)
    strArgument(metavar("TITLE")),  #206 (line in Coconut source)
    strArgument(metavar("AUTHOR")),  #207 (line in Coconut source)
    strArgument(metavar("NAME")))  #208 (line in Coconut source)

commands: Parser = hsubparser(mconcat([command(name, info(parser, progDesc(what))) for name, parser, what in [  #211 (line in Coconut source)
    ("add", (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(add), title_arg), author_arg), "Add a book"), (  #212 (line in Coconut source)
        "lend", (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #214 (line in Coconut source)
        curried(lend_for_weeks), title_arg), name_arg),  #215 (line in Coconut source)
        "Lend a book to someone for three weeks"),  #216 (line in Coconut source)
    ("return", (_coconut_op_U3c_U24_U3e)(return_book, title_arg), "Take back a book"),  #218 (line in Coconut source)
    ("books", pure(list_books), "List every book"),  #219 (line in Coconut source)
    ("late", pure(list_late), "List who has books that they should have returned")]]))  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)


@do  #224 (line in Coconut source)
@_coconut_lazy_annotated  #225 (line in Coconut source)
async def run(path: str, what: Command) -> IO[Unit]:  #225 (line in Coconut source)
    now = await getCurrentTime  #226 (line in Coconut source)
    result = await runSqlite(  #227 (line in Coconut source)
        path, (_coconut_op_U3e_U3e_U3e)(  #228 (line in Coconut source)
        runMigrationSilent(migrateModels([Book, Member, Loan])), what(now.utctDay)))  #229 (line in Coconut source)
    return either(die, _coconut_partial(mapM_, putStrLn), result)  #231 (line in Coconut source)



arguments: Parser = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(run), strArgument(metavar("DATABASE"))), commands)  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)

main: IO[Unit] = ((_coconut_op_U3e_U3e_U3e_U3d)(  #236 (line in Coconut source)
    execParser(  #237 (line in Coconut source)
        info((_coconut_op_U3c_U2a_U2a_U3e)(arguments, helper), progDesc("Keep a library's catalog and loans"))),  #238 (line in Coconut source)
    ident))  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #236 (line in Coconut source)


if __name__ == "__main__":  #244 (line in Coconut source)
    unsafePerformIO(main)  #245 (line in Coconut source)
