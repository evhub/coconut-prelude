#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3990fe01

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_haxl.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Haxl, most of which are the haxl package's own."""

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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import threading  #3 (line in Coconut source)
import time  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #9 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import swapMVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #11 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  #14 (line in Coconut source)
from prelude.Control.Exception import throwIO  #14 (line in Coconut source)
from prelude.Data.Aeson import decode  #15 (line in Coconut source)
from prelude.Data.Aeson import encode  #15 (line in Coconut source)
from prelude.Data.Either import isLeft  #16 (line in Coconut source)
from prelude.Control.Monad import void  #17 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #18 (line in Coconut source)
from prelude.Data.IORef import newIORef  #18 (line in Coconut source)
from prelude.Data.IORef import readIORef  #18 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Haxl.Core")  # NOQA (all of it is tested)  #19 (line in Coconut source)
from prelude.Haxl.Core import *  # NOQA (all of it is tested)  #19 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #19 (line in Coconut source)
from prelude.Haxl.Core import testReportFlag as reports  #20 (line in Coconut source)
from prelude.Haxl.Core.Monad import Done  #21 (line in Coconut source)
from prelude.Haxl.Core.Parallel import biselect  #22 (line in Coconut source)
from prelude.Haxl.DataSource.ConcurrentIO import ConcurrentIO  #23 (line in Coconut source)
from prelude.Haxl.DataSource.ConcurrentIO import ConcurrentIOState  #23 (line in Coconut source)
from prelude.Haxl.DataSource.ConcurrentIO import mkConcurrentIOState  #23 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Haxl.Prelude")  # NOQA (all of it is tested)  #26 (line in Coconut source)
from prelude.Haxl.Prelude import *  # NOQA (all of it is tested)  #26 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #26 (line in Coconut source)
from prelude.Haxl.Prelude import _coconut_op_U2e_U3e  #27 (line in Coconut source)
from prelude.Haxl.Prelude import _coconut_op_U2e_U3d_U3d  #27 (line in Coconut source)
from prelude.Haxl.Prelude import _coconut_op_U2e_U26_U26  #27 (line in Coconut source)
from prelude.Haxl.Prelude import _coconut_op_U2e_U7c_U7c  #27 (line in Coconut source)
from prelude.Haxl.Prelude import _coconut_op_U2e_U2b_U2b  #28 (line in Coconut source)
from prelude.tests.helpers import raised  #29 (line in Coconut source)


testReportFlag = None  # NOQA (pytest would take it for a test)  #32 (line in Coconut source)


# The data sources of haxl's tests:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #38 (line in Coconut source)
class ExampleReq(DataSource[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
    """An example of a data source."""  #39 (line in Coconut source)

    @staticmethod  #41 (line in Coconut source)
    def __dataSourceName__() -> str:  #42 (line in Coconut source)
        return "ExampleDataSource"  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def __fetch__(state: T.Any, flags: Flags, user: T.Any) -> PerformFetch:  #45 (line in Coconut source)
        return _coconut_tail_call_of(SyncFetch)(_coconut_partial(mapM_, _fetch1))  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def __classifyFailure__(  #49 (line in Coconut source)
        user: T.Any,  #50 (line in Coconut source)
        req: T.Any,  #51 (line in Coconut source)
        exc: BaseException  #52 (line in Coconut source)
        ) -> FailureClassification:  #53 (line in Coconut source)
        if (isinstance)(exc, NotFound):  #54 (line in Coconut source)
            return _coconut_tail_call_of(IgnoredForStatsFailure)()  #54 (line in Coconut source)
        return _coconut_tail_call_of(StandardFailure)()  #54 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #54 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #54 (line in Coconut source)

class CountAardvarks(_coconut.NamedTuple("CountAardvarks", [("text", 'str')]), ExampleReq[int]):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('text',)  #57 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        text: str  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #57 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #57 (line in Coconut source)
        __iter_getitem__ = None  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #57 (line in Coconut source)
_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #58 (line in Coconut source)
class ListWombats(_coconut.NamedTuple("ListWombats", [("n", 'int')]), ExampleReq[_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0]]):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('n',)  #58 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        n: int  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #58 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #58 (line in Coconut source)
        __iter_getitem__ = None  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #58 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def _fetch1(fetch: BlockedFetch[T.Any]) -> IO[Unit]:  #61 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #64 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #64 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, CountAardvarks)  #64 (line in Coconut source)
            assert _coconut_case_item_0.text == "BANG"  #64 (line in Coconut source)
            return throwIO(ValueError("BANG"))  #64 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #65 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #65 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, CountAardvarks)  #65 (line in Coconut source)
            assert _coconut_case_item_1.text == "BANG2"  #65 (line in Coconut source)
            _coconut_case_var_0 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[1]  #65 (line in Coconut source)
            return (bind)(putSuccess(_coconut_case_var_0, 1), const(throwIO(ValueError("BANG2"))))  #66 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #67 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #67 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, CountAardvarks)  #67 (line in Coconut source)
            assert _coconut_case_item_2.text == "BANG3"  #67 (line in Coconut source)
            return throwIO(ThreadKilled())  #67 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #68 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #68 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, CountAardvarks)  #68 (line in Coconut source)
            assert _coconut_case_item_3.text == "BANG4"  #68 (line in Coconut source)
            _coconut_case_var_1 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[1]  #68 (line in Coconut source)
            return putFailure(_coconut_case_var_1, NotFound("BANG4"))  #68 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #69 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #69 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, CountAardvarks)  #69 (line in Coconut source)
            text = _coconut_case_item_4.text  #69 (line in Coconut source)
            _coconut_case_var_2 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[1]  #69 (line in Coconut source)
            return putSuccess(_coconut_case_var_2, text.count("a"))  #69 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #70 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #70 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, ListWombats)  #70 (line in Coconut source)
            n = _coconut_case_item_5.n  #70 (line in Coconut source)
            _coconut_case_var_3 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[1]  #70 (line in Coconut source)
            return (putFailure(_coconut_case_var_3, FetchError("too large")) if n > 999999  #71 (line in Coconut source)
                else putSuccess(_coconut_case_var_3, list(range(1, n + 1))))  #72 (line in Coconut source)
        if _coconut.bool():  #74 (line in Coconut source)
            raise _coconut.NotImplementedError  #74 (line in Coconut source)
        raise _coconut.NotImplementedError  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    @_coconut_match_params('1 fetch', {"fetch": 'BlockedFetch[T.Any]', "return": 'IO[Unit]'})  #61 (line in Coconut source)
    def _fetch1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        if not TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #61 (line in Coconut source)
        # (data sources shouldn't throw exceptions, but if they do, their requests get them)
        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if not TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch))) if _coconut_match_args_len == 1 else False  #64 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #64 (line in Coconut source)
                if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch))):  #64 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #64 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_0[0]  #64 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, CountAardvarks if TYPE_CHECKING or _coconut_type(CountAardvarks) is _coconut_type else _coconut_checkable(CountAardvarks)):  #64 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, CountAardvarks, 'CountAardvarks', 1)  #64 (line in Coconut source)
                                if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == "BANG"):  #64 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                        _coconut_match_check_0 = True  #64 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #64 (line in Coconut source)
                            _coconut_match_check_0 = None  #64 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, BlockedFetch, 'BlockedFetch', 2, ())  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)

                    return _coconut_tail_call_of(throwIO)(ValueError("BANG"))  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #65 (line in Coconut source)
                if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #65 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch))):  #65 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, BlockedFetch, 'BlockedFetch', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #65 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #65 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #65 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_5[1]  #65 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, CountAardvarks if TYPE_CHECKING or _coconut_type(CountAardvarks) is _coconut_type else _coconut_checkable(CountAardvarks)):  #65 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, CountAardvarks, 'CountAardvarks', 1)  #65 (line in Coconut source)
                                if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[0] == "BANG2"):  #65 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                        _coconut_match_check_0 = True  #65 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #65 (line in Coconut source)
                            _coconut_match_check_0 = None  #65 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, BlockedFetch, 'BlockedFetch', 2, ())  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)
                    var = _coconut_match_set_name_var  #65 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(putSuccess(var, 1), const(throwIO(ValueError("BANG2"))))  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #67 (line in Coconut source)
                if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #67 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch))):  #67 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, BlockedFetch, 'BlockedFetch', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #67 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #67 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #67 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, CountAardvarks if TYPE_CHECKING or _coconut_type(CountAardvarks) is _coconut_type else _coconut_checkable(CountAardvarks)):  #67 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, CountAardvarks, 'CountAardvarks', 1)  #67 (line in Coconut source)
                                if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_11[0] == "BANG3"):  #67 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                        _coconut_match_check_0 = True  #67 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #67 (line in Coconut source)
                            _coconut_match_check_0 = None  #67 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, BlockedFetch, 'BlockedFetch', 2, ())  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)

                    return _coconut_tail_call_of(throwIO)(ThreadKilled())  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #68 (line in Coconut source)
                if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #68 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch))):  #68 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, BlockedFetch, 'BlockedFetch', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #68 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #68 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13[0]  #68 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_13[1]  #68 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_14, CountAardvarks if TYPE_CHECKING or _coconut_type(CountAardvarks) is _coconut_type else _coconut_checkable(CountAardvarks)):  #68 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, CountAardvarks, 'CountAardvarks', 1)  #68 (line in Coconut source)
                                if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_15[0] == "BANG4"):  #68 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                        _coconut_match_check_0 = True  #68 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #68 (line in Coconut source)
                            _coconut_match_check_0 = None  #68 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, BlockedFetch, 'BlockedFetch', 2, ())  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    var = _coconut_match_set_name_var  #68 (line in Coconut source)

                    return _coconut_tail_call_of(putFailure)(var, NotFound("BANG4"))  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #69 (line in Coconut source)
                if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #69 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch))):  #69 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, BlockedFetch, 'BlockedFetch', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #69 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #69 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_17[0]  #69 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_17[1]  #69 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_18, CountAardvarks if TYPE_CHECKING or _coconut_type(CountAardvarks) is _coconut_type else _coconut_checkable(CountAardvarks)):  #69 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, CountAardvarks, 'CountAardvarks', 1)  #69 (line in Coconut source)
                                if _coconut_match_temp_19 is not None:  #69 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_19[0]  #69 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                        _coconut_match_check_0 = True  #69 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #69 (line in Coconut source)
                            _coconut_match_check_0 = None  #69 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, BlockedFetch, 'BlockedFetch', 2, ())  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    text = _coconut_match_set_name_text  #69 (line in Coconut source)
                    var = _coconut_match_set_name_var  #69 (line in Coconut source)

                    return _coconut_tail_call_of(putSuccess)(var, text.count("a"))  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #70 (line in Coconut source)
                if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #70 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch))):  #70 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, BlockedFetch, 'BlockedFetch', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_20 else _coconut_match_temp_20  # type: _coconut_matched_fields  #70 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #70 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21[0]  #70 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_21[1]  #70 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_22, ListWombats if TYPE_CHECKING or _coconut_type(ListWombats) is _coconut_type else _coconut_checkable(ListWombats)):  #70 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, ListWombats, 'ListWombats', 1)  #70 (line in Coconut source)
                                if _coconut_match_temp_23 is not None:  #70 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_23[0]  #70 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                        _coconut_match_check_0 = True  #70 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #70 (line in Coconut source)
                            _coconut_match_check_0 = None  #70 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_20, BlockedFetch, 'BlockedFetch', 2, ())  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    n = _coconut_match_set_name_n  #70 (line in Coconut source)
                    var = _coconut_match_set_name_var  #70 (line in Coconut source)

                    if n > 999999:  #71 (line in Coconut source)
                        return _coconut_tail_call_of(putFailure)(var, FetchError("too large"))  #71 (line in Coconut source)
                    return _coconut_tail_call_of(putSuccess)(var, list(range(1, n + 1)))  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)

                raise ValueError(fetch)  #75 (line in Coconut source)



        if not _coconut_match_check_0:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fetch1', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #61 (line in Coconut source)




@_coconut_tco  #78 (line in Coconut source)
def exampleEnv() -> Env[Unit, T.Any]:  #78 (line in Coconut source)
    env = unIO(initEnv(stateSet(ExampleReq, (), stateEmpty), ()))  #79 (line in Coconut source)
    return _coconut_tail_call_of(_reporting)(env)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exampleEnv)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _reporting(env: Env[T.Any, T.Any]) -> Env[T.Any, T.Any]:  #83 (line in Coconut source)
    return _coconut_tail_call_of(env.with_)(  #83 (line in Coconut source)
        flags=Flags(report=setReportFlag(ReportFetchStats(), defaultReportFlags)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reporting)  #83 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #88 (line in Coconut source)
class TAOReq(DataSource[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #88 (line in Coconut source)
    """A graph of friends, that's fetched in the background if its state is True."""  #89 (line in Coconut source)

    @staticmethod  #91 (line in Coconut source)
    def __dataSourceName__() -> str:  #92 (line in Coconut source)
        return "MockTAO"  #92 (line in Coconut source)


    @staticmethod  #94 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def __fetch__(state: bool, flags: Flags, user: T.Any) -> PerformFetch:  #95 (line in Coconut source)
        if state:  #96 (line in Coconut source)
            return _coconut_tail_call_of(backgroundFetchSeq)(lambda req: IO(lambda: _friends(req)))  #96 (line in Coconut source)
        return _coconut_tail_call_of(SyncFetch)(_coconut_lambda_partial(mapM_, lambda f: putResult(f.result, _friends(f.req))))  #97 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #95 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #95 (line in Coconut source)

_coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #101 (line in Coconut source)
class FriendsOf(_coconut.NamedTuple("FriendsOf", [("user", 'int')]), TAOReq[_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_1]]):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('user',)  #101 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #101 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #101 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        user: int  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (user,) = _coconut.data_field_getters(1)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #101 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #101 (line in Coconut source)
        __iter_getitem__ = None  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('user',))  #101 (line in Coconut source)

_FRIENDS = {  #103 (line in Coconut source)
    1: list(range(5, 11)),  #104 (line in Coconut source)
    2: list(range(7, 13)),  #105 (line in Coconut source)
    3: list(range(10, 16)),  #106 (line in Coconut source)
    4: list(range(15, 20))}  #107 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _friends(req: FriendsOf) -> Either[BaseException, _coconut.typing.Sequence[int]]:  #111 (line in Coconut source)
    if req.user in _FRIENDS:  #112 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_FRIENDS[req.user])  #112 (line in Coconut source)
    return _coconut_tail_call_of(except_)(NotFound(show(req)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_friends)  #111 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def taoEnv(future: bool) -> Env[T.Any, T.Any]:  #116 (line in Coconut source)
    return _coconut_tail_call_of(_reporting)(unIO(initEnv(  #116 (line in Coconut source)
        stateSet(ConcurrentIO, ConcurrentIOState(), stateSet(TAOReq, future, stateEmpty)),  #117 (line in Coconut source)
        {"A": 1, "B": 2, "C": 3, "D": 4})))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taoEnv)  #116 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def lookupInput(name: str) -> GenHaxl[T.Any, T.Any, int]:  #122 (line in Coconut source)
    return _coconut_tail_call_of(env)(_coconut_attritemgetter('userEnv', (False, (name))))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupInput)  #122 (line in Coconut source)


id1 = lookupInput("A")  #125 (line in Coconut source)
id2 = lookupInput("B")  #126 (line in Coconut source)
id3 = lookupInput("C")  #127 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def friendCount(user: T.Any) -> GenHaxl[T.Any, T.Any, int]:  #130 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #130 (line in Coconut source)
        len, (bind)(user, FriendsOf))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(friendCount)  #130 (line in Coconut source)


@do  #135 (line in Coconut source)
@_coconut_lazy_annotated  #136 (line in Coconut source)
async def batching1() -> GenHaxl[T.Any, T.Any, int]:  #136 (line in Coconut source)
    a = await id1  #137 (line in Coconut source)
    b = await id2  #138 (line in Coconut source)
    return fmap(len, liftA2((_coconut.operator.add), FriendsOf(a), FriendsOf(b)))  #139 (line in Coconut source)



@do  #142 (line in Coconut source)
@_coconut_lazy_annotated  #143 (line in Coconut source)
async def batching2() -> GenHaxl[T.Any, T.Any, int]:  #143 (line in Coconut source)
    a = await id1  #144 (line in Coconut source)
    b = await id2  #145 (line in Coconut source)
    fs = await mapM(FriendsOf, [a, b])  #146 (line in Coconut source)
    return (  #147 (line in Coconut source)
        (pure)(  #151 (line in Coconut source)
        (sum)(  #150 (line in Coconut source)
        (map)(len, fs))))  #149 (line in Coconut source)



batching3 = fmap(len, (_coconut_op_U2e_U2b_U2b)(((bind)(id1, FriendsOf)), ((bind)(id2, FriendsOf))))  #155 (line in Coconut source)
batching4 = friendCount(id1) + friendCount(id2)  #156 (line in Coconut source)
batching5 = ifThenElse((_coconut_op_U2e_U3e)(friendCount(id1), friendCount(id2)), pure(1), pure(2))  #157 (line in Coconut source)
batching7 = ifThenElse((_coconut_op_U2e_U3e)(  #158 (line in Coconut source)
    friendCount(id1), 0), friendCount(id1) + friendCount(id2), pure(0))  #159 (line in Coconut source)
batching8 = ifThenElse(  #161 (line in Coconut source)
    (_coconut_op_U2e_U7c_U7c)(((_coconut_op_U2e_U3d_U3d)(friendCount(id3), 0)), ((_coconut_op_U2e_U26_U26)(((_coconut_op_U2e_U3e)(friendCount(id1), 0)), ((_coconut_op_U2e_U3e)(friendCount(id2), 0))))),  #162 (line in Coconut source)
    friendCount(id1) + friendCount(id2),  #163 (line in Coconut source)
    pure(0))  #164 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _fetches(env: Env[T.Any, T.Any]) -> int:  #168 (line in Coconut source)
    return _coconut_tail_call_of(numFetches)(unIO(readIORef(env.statsRef)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fetches)  #168 (line in Coconut source)


@pytest.mark.parametrize("future", [False, True])  #171 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
def test_batching(future) -> None:  #172 (line in Coconut source)
    batchings = [  #173 (line in Coconut source)
        batching1(), batching2(), batching3, batching4, batching5,  #174 (line in Coconut source)
        sequence([batching1(), batching2(), batching3, batching4, batching5]),  #175 (line in Coconut source)
        batching7, batching8,  #176 (line in Coconut source)
        (seqM)(((bind)(id1, FriendsOf)), friendCount(id2))]  #177 (line in Coconut source)
    envs = [taoEnv(future) for _ in batchings]  #179 (line in Coconut source)
    assert [unIO(runHaxl(env, b)) for env, b in zip(envs, batchings)] == [  #180 (line in Coconut source)
        12, 12, 12, 12, 2, [12, 12, 12, 12, 2], 12, 12, 6]  #181 (line in Coconut source)
    # (that is what needs one after another: 8 looks at friends of C before anything else)
    if not future:  #184 (line in Coconut source)
        assert [  #185 (line in Coconut source)
            len([  #186 (line in Coconut source)
                    s  #188 (line in Coconut source)
                    for s in unIO(readIORef(env.statsRef)).fetches  #189 (line in Coconut source)
                    if (isinstance)(s, FetchBatch)])  #190 (line in Coconut source)
            for env in envs  #193 (line in Coconut source)
            ] == [1, 1, 1, 1, 1, 1, 2, 3, 2]  #194 (line in Coconut source)



@pytest.mark.parametrize("future", [False, True])  #197 (line in Coconut source)
@_coconut_lazy_annotated  #198 (line in Coconut source)
def test_caching(future) -> None:  #198 (line in Coconut source)
    nf = friendCount  #199 (line in Coconut source)
    cases = [  #200 (line in Coconut source)
        nf(id1) + nf(id2) + nf(id3) + nf(id3),  #201 (line in Coconut source)
        ifThenElse((_coconut_op_U2e_U3e)(nf(id1), 0), nf(id2) + nf(id3), pure(0)),  #202 (line in Coconut source)
        ifThenElse((_coconut_op_U2e_U3e)(nf(id1), 0), nf(id1) + nf(id2) + nf(id3), pure(0))]  #203 (line in Coconut source)
    envs = [taoEnv(future) for _ in cases]  #205 (line in Coconut source)
    assert [unIO(runHaxl(env, m)) for env, m in zip(envs, cases)] == [24, 12, 18]  #206 (line in Coconut source)
    assert [_fetches(env) for env in envs] == [3, 3, 3]  #207 (line in Coconut source)

    # the caches can be used again, for another environment, even without a data source
    old = envs[0]  #210 (line in Coconut source)
    new = unIO(initEnvWithData(stateEmpty, old.userEnv, caches(old)))  #211 (line in Coconut source)
    assert unIO(readIORef(new.callIdRef)) > 0  #212 (line in Coconut source)
    assert unIO(runHaxl(new, batching7)) == 12  #213 (line in Coconut source)

    # and without caching, things are fetched again
    forgetful = taoEnv(future)  #216 (line in Coconut source)
    assert unIO(runHaxl(  #217 (line in Coconut source)
        forgetful.with_(flags=forgetful.flags._replace(caching=0)), cases[2]  #218 (line in Coconut source)
        )) == 18  #219 (line in Coconut source)
    assert _fetches(forgetful) == 4  #220 (line in Coconut source)



@pytest.mark.parametrize("future", [False, True])  #223 (line in Coconut source)
@_coconut_lazy_annotated  #224 (line in Coconut source)
def test_exceptions(future) -> None:  #224 (line in Coconut source)
    run = lambda m: unIO(runHaxl(taoEnv(future), m))  #225 (line in Coconut source)
    assert run(withDefault([], FriendsOf(101))) == []  #226 (line in Coconut source)
    assert run(  #227 (line in Coconut source)
        liftA2((_coconut.operator.add), withDefault([], FriendsOf(101)), withDefault([], FriendsOf(2)))  #228 (line in Coconut source)
        ) == [7, 8, 9, 10, 11, 12]  #229 (line in Coconut source)
    assert raised(lambda: run(FriendsOf(101))) == NotFound("FriendsOf 101")  #230 (line in Coconut source)

    # which exception comes out doesn't depend on what has been fetched already
    m = try_(sequence([  #233 (line in Coconut source)
        (bind)(((bind)(id1, FriendsOf)), const(throw(NotFound("xxx")))),  #234 (line in Coconut source)
        throw(NotFound("yyy"))])  #235 (line in Coconut source)
        , NotFound)  #236 (line in Coconut source)
    env = taoEnv(future)  #237 (line in Coconut source)
    assert unIO(runHaxl(env, m)) == Left(NotFound("xxx"))  #238 (line in Coconut source)
    assert unIO(runHaxl(env, m)) == Left(NotFound("xxx"))  #239 (line in Coconut source)



@pytest.mark.parametrize("future", [False, True])  #242 (line in Coconut source)
@_coconut_lazy_annotated  #243 (line in Coconut source)
def test_pOr_pAnd(future) -> None:  #243 (line in Coconut source)
    env = taoEnv(future)  #244 (line in Coconut source)
    run = lambda m: unIO(runHaxl(env, m))  #245 (line in Coconut source)
    bools = [False, True]  #246 (line in Coconut source)
    pairs = [(x, y) for x in bools for y in bools]  #247 (line in Coconut source)
    assert [run((pOr)(pure(x), pure(y))) for x, y in pairs] == [False, True, True, True]  #248 (line in Coconut source)
    assert [run((pAnd)(pure(x), pure(y))) for x, y in pairs] == [False, False, False, True]  #249 (line in Coconut source)

    foo = NotFound("foo")  #251 (line in Coconut source)
    cases = [(pOr, True), (pAnd, False)]  #252 (line in Coconut source)
    assert [run(try_((op)(pure(x), throw(foo)))) for op, x in cases] == [  #253 (line in Coconut source)
        Right(True), Right(False)]  #254 (line in Coconut source)
    assert [run(try_((op)(throw(foo), pure(x)))) for op, x in cases] == [Left(foo),] * 2  #256 (line in Coconut source)

    # if one of them has to wait, the other can be what decides
    late = lambda n: (bind)(FriendsOf(n), const(throw(foo)))  #259 (line in Coconut source)
    assert [run(try_((op)(late(1), pure(x)))) for op, x in cases] == [  #260 (line in Coconut source)
        Right(True), Right(False)]  #261 (line in Coconut source)
    run(FriendsOf(1))  #263 (line in Coconut source)
    assert [run(try_((op)(late(1), pure(x)))) for op, x in cases] == [Left(foo),] * 2  #264 (line in Coconut source)
    assert [run(try_((op)(late(2), pure(not x)))) for op, x in cases] == [Left(foo),] * 2  #265 (line in Coconut source)

    assert (  #267 (line in Coconut source)
        run(biselect(pure(Right(1)), (bind)(FriendsOf(3), (lambda xs: pure(Right(len(xs)))))))  #268 (line in Coconut source)
        == Right((1, 6)))  #269 (line in Coconut source)
    assert (  #271 (line in Coconut source)
        run(biselect((bind)(FriendsOf(4), const(pure(Right(1)))), pure(Left("no"))))  #272 (line in Coconut source)
        == Left("no"))  #273 (line in Coconut source)
    assert (isinstance)(run(unsafeChooseFirst(FriendsOf(4), pure(3))), (Left, Right))  #275 (line in Coconut source)
    assert run(unsafeChooseFirst(pure(2), pure(3))) == Left(2)  #276 (line in Coconut source)


# TestExampleDataSource:



def test_example() -> None:  #282 (line in Coconut source)
    env = exampleEnv()  #283 (line in Coconut source)
    assert unIO(runHaxl(env, CountAardvarks("abcabc") + fmap(len, ListWombats(3)))) == 5  #284 (line in Coconut source)
    (stats,) = unIO(readIORef(env.statsRef)).fetches  #285 (line in Coconut source)
    assert (isinstance)(stats, FetchBatch)  #286 (line in Coconut source)
    assert (stats.fetchDataSource, stats.fetchBatchSize) == ("ExampleDataSource", 2)  #287 (line in Coconut source)
    assert len(stats.fetchIds) == 2  #288 (line in Coconut source)
    assert ppStats(unIO(readIORef(env.statsRef))).startswith("[")  #289 (line in Coconut source)
    assert "1 - ExampleDataSource: 2 fetches (" in ppStats(unIO(readIORef(env.statsRef)))  #290 (line in Coconut source)
    assert '"datasource":"ExampleDataSource"' in str(encode(stats))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_example)  #282 (line in Coconut source)


def test_order() -> None:  #294 (line in Coconut source)
    env = exampleEnv()  #295 (line in Coconut source)
    ref = unIO(newIORef([]))  #296 (line in Coconut source)
    tick = lambda n: unsafeLiftIO(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [n,]}, 2, ()))))  #297 (line in Coconut source)

    @do  #299 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"GenHaxl": lambda: not TYPE_CHECKING and GenHaxl, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #300 (line in Coconut source)
    async def left() -> GenHaxl[T.Any, T.Any, int]:  #300 (line in Coconut source)
        await tick(1)  #301 (line in Coconut source)
        r = await CountAardvarks("abcabc")  #302 (line in Coconut source)
        await tick(2)  #303 (line in Coconut source)
        return pure(r)  #304 (line in Coconut source)


    @do  #306 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"GenHaxl": lambda: not TYPE_CHECKING and GenHaxl, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #307 (line in Coconut source)
    async def right() -> GenHaxl[T.Any, T.Any, int]:  #307 (line in Coconut source)
        await tick(3)  #308 (line in Coconut source)
        r = await ListWombats(3)  #309 (line in Coconut source)
        await tick(4)  #310 (line in Coconut source)
        return pure(len(r))  #311 (line in Coconut source)


    assert unIO(runHaxl(env, left() + right())) == 5  #313 (line in Coconut source)
    assert unIO(readIORef(ref)) == [1, 3, 2, 4]  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_order)  #294 (line in Coconut source)


def test_cacheRequest() -> None:  #317 (line in Coconut source)
    env = exampleEnv()  #318 (line in Coconut source)

    @do  #320 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"GenHaxl": lambda: not TYPE_CHECKING and GenHaxl, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #321 (line in Coconut source)
    async def known() -> GenHaxl[T.Any, T.Any, int]:  #321 (line in Coconut source)
        await cacheRequest(CountAardvarks("xxx"), Right(3))  #322 (line in Coconut source)
        await cacheRequest(ListWombats(1000000), Right([1, 2, 3]))  #323 (line in Coconut source)
        return CountAardvarks("xxx") + fmap(len, ListWombats(1000000))  #324 (line in Coconut source)


    assert unIO(runHaxl(env, known())) == 6  #326 (line in Coconut source)
    failing = (  #327 (line in Coconut source)
        (seqM)(  #329 (line in Coconut source)
        cacheRequest(CountAardvarks("yyy"), except_(NotFound("yyy"))),  #328 (line in Coconut source)
        CountAardvarks("yyy")))  #329 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(env, failing))) == NotFound("yyy")  #331 (line in Coconut source)
    assert raised(  #332 (line in Coconut source)
        lambda: unIO(runHaxl(env, cacheRequest(CountAardvarks("xxx"), Right(4))))  #333 (line in Coconut source)
        ) == DataSourceError("cacheRequest: request is already in the cache")  #334 (line in Coconut source)
    assert unIO(runHaxl(env,  #335 (line in Coconut source)
        (seqM)(dupableCacheRequest(CountAardvarks("xxx"), Right(4)), CountAardvarks("xxx"))  #336 (line in Coconut source)
        )) == 4  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cacheRequest)  #317 (line in Coconut source)


@do  #340 (line in Coconut source)
@_coconut_lazy_annotated  #341 (line in Coconut source)
async def _wombats() -> GenHaxl[T.Any, T.Any, int]:  #341 (line in Coconut source)
    a = await ListWombats(10)  #342 (line in Coconut source)
    b = await ListWombats(20)  #343 (line in Coconut source)
    return pure(len(a) + len(b))  #344 (line in Coconut source)



@pytest.mark.parametrize("cached", [cachedComputation, memo])  #347 (line in Coconut source)
@_coconut_lazy_annotated  #348 (line in Coconut source)
def test_cachedComputation(cached, capsys) -> None:  #348 (line in Coconut source)
    env = exampleEnv()  #349 (line in Coconut source)
    x = cached(CountAardvarks("ababa"), _wombats())  #350 (line in Coconut source)
    tracing = env.with_(flags=env.flags._replace(trace=3))  #351 (line in Coconut source)
    assert unIO(runHaxl(tracing, x + x + CountAardvarks("baba"))) == 62  #352 (line in Coconut source)
    assert _fetches(env) == 3  #353 (line in Coconut source)
    assert "Batch data fetch round: 2 ExampleDataSource sync" in capsys.readouterr().out  #354 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(env, preCacheComputation(CountAardvarks("ababa"), pure(1))))) == (  #355 (line in Coconut source)
        InvalidParameter("preCacheComputation: key is already cached")  #356 (line in Coconut source)
        if cached is cachedComputation  #357 (line in Coconut source)
        else None)  #358 (line in Coconut source)



def test_cacheResult() -> None:  #362 (line in Coconut source)
    env = exampleEnv()  #363 (line in Coconut source)
    ref = unIO(newIORef(0))  #364 (line in Coconut source)
    request = cacheResult(  #365 (line in Coconut source)
        CountAardvarks("ababa"), (seqM)(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), readIORef(ref)))  #366 (line in Coconut source)
    assert unIO(runHaxl(env, request + request)) == 2  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cacheResult)  #362 (line in Coconut source)


def test_failures() -> None:  #371 (line in Coconut source)
    env = exampleEnv()  #372 (line in Coconut source)
    m = try_(liftA2((_coconut.operator.add), ListWombats(1000000), ListWombats(1000001)), FetchError)  #373 (line in Coconut source)
    assert unIO(runHaxl(env, m)) == Left(FetchError("too large"))  #374 (line in Coconut source)
    assert [  #375 (line in Coconut source)
        s.fetchFailures for s in unIO(readIORef(env.statsRef)).fetches  #376 (line in Coconut source)
        if (isinstance)(s, FetchBatch)] == [2,]  #377 (line in Coconut source)
    unIO(runHaxl(env, try_(CountAardvarks("BANG4"))))  #379 (line in Coconut source)
    (last, *_) = unIO(readIORef(env.statsRef)).fetches  #380 (line in Coconut source)
    assert (  #381 (line in Coconut source)
        (isinstance)(last, FetchBatch)  #382 (line in Coconut source)
        and (last.fetchFailures, last.fetchIgnoredFailures) == (0, 1))  #383 (line in Coconut source)

    results = [unIO(runHaxl(env, try_(CountAardvarks(s)))) for s in ("BANG", "BANG2")]  #386 (line in Coconut source)
    assert [repr(r.x) for r in results] == ["ValueError('BANG')", "ValueError('BANG2')"]  #387 (line in Coconut source)

    # an asynchronous exception isn't caught
    killed = try_(fmap(len, ListWombats(100)) + CountAardvarks("BANG3"))  #390 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runHaxl(exampleEnv(), killed))), ThreadKilled)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures)  #371 (line in Coconut source)


def test_dumpCache() -> None:  #394 (line in Coconut source)
    env = exampleEnv()  #395 (line in Coconut source)
    unIO(  #396 (line in Coconut source)
        runHaxl(  #397 (line in Coconut source)
            env,  #398 (line in Coconut source)
            (seqM)(try_(CountAardvarks("BANG4")),  #399 (line in Coconut source)
                ((pair)(CountAardvarks("xaxaxa"), ListWombats(3))))))  #400 (line in Coconut source)
    assert sorted(unIO(runHaxl(env, dumpCacheAsHaskell)).splitlines()) == [  #404 (line in Coconut source)
        '  cacheRequest (CountAardvarks "BANG4") (except (NotFound "BANG4"))',  #405 (line in Coconut source)
        '  cacheRequest (CountAardvarks "xaxaxa") (Right (3))',  #406 (line in Coconut source)
        "  cacheRequest (ListWombats 3) (Right ([1,2,3]))",  #407 (line in Coconut source)
        "loadCache :: GenHaxl u w ()",  #408 (line in Coconut source)
        "loadCache = do"]  #409 (line in Coconut source)
    program = unIO(runHaxl(env, dumpCacheAsCoconut))  #411 (line in Coconut source)
    load = exec_(program)["loadCache"]  #412 (line in Coconut source)
    empty = unIO(emptyEnv(()))  #413 (line in Coconut source)
    unIO(runHaxl(empty, load()))  #414 (line in Coconut source)
    assert (  #415 (line in Coconut source)
        unIO(runHaxl(empty, CountAardvarks("xaxaxa") + fmap(len, ListWombats(3)))) == 6)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dumpCache)  #394 (line in Coconut source)


def exec_(program: str) -> dict[str, T.Any]:  #420 (line in Coconut source)
    api = pytest.importorskip("coconut.api")  #421 (line in Coconut source)
    state = api.get_state(False)  #422 (line in Coconut source)
    api.setup(state=state, target="sys")  #423 (line in Coconut source)
    scope = globals() | {}  #424 (line in Coconut source)
    exec(api.parse(program, "lenient", state), scope)  #425 (line in Coconut source)
    return scope  #426 (line in Coconut source)


# MemoizationTests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exec_)  #420 (line in Coconut source)


@do  #432 (line in Coconut source)
@_coconut_lazy_annotated  #433 (line in Coconut source)
async def _twice(m: T.Any) -> GenHaxl[T.Any, T.Any, T.Any]:  #433 (line in Coconut source)
    x = await m  #434 (line in Coconut source)
    y = await m  #435 (line in Coconut source)
    return pure((x, y))  #436 (line in Coconut source)



def test_memo() -> None:  #439 (line in Coconut source)
    env = exampleEnv()  #440 (line in Coconut source)
    wombats = unIO(runHaxl(env, ListWombats(100)))  #441 (line in Coconut source)
    twice = lambda memoVar: _twice(runMemo(memoVar))  #442 (line in Coconut source)
    assert unIO(runHaxl(env, (bind)(newMemoWith(ListWombats(100)), twice))) == (  #443 (line in Coconut source)
        wombats, wombats)  #444 (line in Coconut source)

    ref = unIO(newIORef(0))  #447 (line in Coconut source)
    impure = unsafeLiftIO((seqM)(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), readIORef(ref)))  #448 (line in Coconut source)
    assert unIO(runHaxl(env, (bind)(newMemoWith(impure), twice))) == (1, 1)  #449 (line in Coconut source)
    assert unIO(runHaxl(env, (bind)(memoize(impure), _twice))) == (2, 2)  #450 (line in Coconut source)

    @do  #452 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"GenHaxl": lambda: not TYPE_CHECKING and GenHaxl, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #453 (line in Coconut source)
    async def dependent() -> GenHaxl[T.Any, T.Any, int]:  #453 (line in Coconut source)
        f = await newMemo  #454 (line in Coconut source)
        g = await newMemo  #455 (line in Coconut source)
        await prepareMemo(f, pure(42))  #456 (line in Coconut source)
        await prepareMemo(g, fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), runMemo(f)))  #457 (line in Coconut source)
        a = await runMemo(f)  #458 (line in Coconut source)
        b = await runMemo(g)  #459 (line in Coconut source)
        return pure(a + b)  #460 (line in Coconut source)


    assert unIO(runHaxl(env, dependent())) == 85  #462 (line in Coconut source)
    assert raised(  #463 (line in Coconut source)
        lambda: unIO(runHaxl(env, (bind)(newMemo, runMemo)))  #464 (line in Coconut source)
        ) == CriticalError("Attempting to run empty memo.")  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_memo)  #439 (line in Coconut source)


def test_memoize_functions() -> None:  #468 (line in Coconut source)
    env = exampleEnv()  #469 (line in Coconut source)
    ref = unIO(newIORef([]))  #470 (line in Coconut source)

    @_coconut_tco  #472 (line in Coconut source)
    def noted(*args):  #472 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(unsafeLiftIO(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [args,]}, 2, ())))), pure(sum(args)))  #473 (line in Coconut source)


    @do  #475 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"GenHaxl": lambda: not TYPE_CHECKING and GenHaxl, "T": lambda: not TYPE_CHECKING and T})  #476 (line in Coconut source)
    async def both() -> GenHaxl[T.Any, T.Any, T.Any]:  #476 (line in Coconut source)
        f = await memoize1(noted)  #477 (line in Coconut source)
        g = await memoize2(noted)  #478 (line in Coconut source)
        return sequence([f(1), f(2), f(1), g(1, 2), g(2, 1), g(1, 2)])  #479 (line in Coconut source)


    assert unIO(runHaxl(env, both())) == [1, 2, 1, 3, 3, 3]  #481 (line in Coconut source)
    assert unIO(readIORef(ref)) == [(1,), (2,), (1, 2), (2, 1)]  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_memoize_functions)  #468 (line in Coconut source)


def test_deep() -> None:  #485 (line in Coconut source)
    env = exampleEnv()  #486 (line in Coconut source)
    # a memoized function that needs itself, many times
    known = lambda x: GenHaxl(const(Done(x)))  #488 (line in Coconut source)
    fib = lambda n: known(n) if n < 2 else memo(("fib", n), fib(n - 1) + fib(n - 2))  #489 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    def _coconut_lambda_0(n: int):  #490 (line in Coconut source)
        return _coconut_tail_call_of((bind))(known(1), const(fib(n)))  #490 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #490 (line in Coconut source)



    lazily = _coconut_lambda_0  #490 (line in Coconut source)
    assert unIO(runHaxl(env, lazily(20))) == 6765  #491 (line in Coconut source)
    @_coconut_tco  #492 (line in Coconut source)
    def _coconut_lambda_1(n: int):  #492 (line in Coconut source)
        return _coconut_tail_call_of(memo)(  #492 (line in Coconut source)
            ("count", n), (bind)(known(()), (lambda _: known(0) if n == 0 else counting(n - 1) + 1)))  #493 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"int": lambda: int})  #492 (line in Coconut source)



    counting = _coconut_lambda_1  #492 (line in Coconut source)
    assert unIO(runHaxl(env, counting(5000))) == 5000  #495 (line in Coconut source)

    # and many requests, at the same time and one after another
    wide = unIO(runHaxl(env, mapM(ListWombats, list(range(3000)))))  #498 (line in Coconut source)
    assert [len(xs) for xs in wide] == list(range(3000))  #499 (line in Coconut source)
    assert numFetches(unIO(readIORef(env.statsRef))) == 3000  #500 (line in Coconut source)
    @_coconut_tco  #501 (line in Coconut source)
    def _coconut_lambda_2(n: int):  #501 (line in Coconut source)
        if n == 0:  #501 (line in Coconut source)
            return _coconut_tail_call_of(pure)(0)  #501 (line in Coconut source)
        return _coconut_tail_call_of((bind))(ListWombats(n + 5000),  #501 (line in Coconut source)
            (lambda _: chain(n - 1)))  #502 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"int": lambda: int})  #501 (line in Coconut source)



    chain = _coconut_lambda_2  #501 (line in Coconut source)
    assert unIO(runHaxl(env, chain(1000))) == 0  #504 (line in Coconut source)


# WriteTests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep)  #485 (line in Coconut source)


class SimpleWrite(_coconut.NamedTuple("SimpleWrite", [("text", 'str')])):  #510 (line in Coconut source)
    __slots__ = ()  #510 (line in Coconut source)
    _coconut_is_data = True  #510 (line in Coconut source)
    __match_args__ = ('text',)  #510 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #510 (line in Coconut source)
    def __eq__(self, other):  #510 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #510 (line in Coconut source)
    def __hash__(self):  #510 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #510 (line in Coconut source)
    if not TYPE_CHECKING:  #510 (line in Coconut source)
        text: str  #510 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #510 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #510 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #510 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #510 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #510 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #510 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #510 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #510 (line in Coconut source)


@do  #513 (line in Coconut source)
@_coconut_lazy_annotated  #514 (line in Coconut source)
async def innerWrite() -> GenHaxl[T.Any, T.Any, int]:  #514 (line in Coconut source)
    await tellWrite("inner")  #515 (line in Coconut source)
    return pure(0)  #516 (line in Coconut source)



@do  #519 (line in Coconut source)
@_coconut_lazy_annotated  #520 (line in Coconut source)
async def outerWrite() -> GenHaxl[T.Any, T.Any, int]:  #520 (line in Coconut source)
    await tellWrite("outer1")  #521 (line in Coconut source)
    inner = await newMemoWith(innerWrite())  #522 (line in Coconut source)
    await runMemo(inner)  #523 (line in Coconut source)
    await runMemo(inner)  #524 (line in Coconut source)
    await tellWrite("outer2")  #525 (line in Coconut source)
    return pure(1)  #526 (line in Coconut source)



@do  #529 (line in Coconut source)
@_coconut_lazy_annotated  #530 (line in Coconut source)
async def nonMemoWrites() -> GenHaxl[T.Any, T.Any, int]:  #530 (line in Coconut source)
    await tellWrite("inner")  #531 (line in Coconut source)
    await tellWriteNoMemo("inner not memo")  #532 (line in Coconut source)
    return pure(0)  #533 (line in Coconut source)



def _written(m: T.Any, env: T.Any=None) -> (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[str]]):  #536 (line in Coconut source)
    x, writes = unIO(runHaxlWithWrites((unIO(emptyEnv(())) if env is None else env), m))  #537 (line in Coconut source)
    return (x, flattenWT(writes))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #536 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def _repeated(n: int, m: T.Any) -> T.Any:  #541 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newMemoWith(m),  #541 (line in Coconut source)
        (lambda var: sequence([runMemo(var),] * n)))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeated)  #541 (line in Coconut source)


def test_writes() -> None:  #546 (line in Coconut source)
    assert _written(sequence([innerWrite(),] * 4)) == ([0,] * 4, ["inner",] * 4)  #547 (line in Coconut source)
    assert _written(_repeated(4, innerWrite())) == ([0,] * 4, ["inner",] * 4)  #548 (line in Coconut source)
    assert _written(  #549 (line in Coconut source)
        (bind)(  #551 (line in Coconut source)
        newMemoWith(innerWrite()),  #550 (line in Coconut source)
        (lambda v: sequence([(seqAr)(innerWrite(), runMemo(v)),] * 4)))) == (  #551 (line in Coconut source)
        [0,] * 4, ["inner",] * 8)  #552 (line in Coconut source)
    assert _written(_repeated(4, outerWrite())) == (  #553 (line in Coconut source)
        [1,] * 4, ["outer1", "inner", "inner", "outer2"] * 4)  #554 (line in Coconut source)
    assert _written(sequence([nonMemoWrites(),] * 4)) == (  #556 (line in Coconut source)
        [0,] * 4, ["inner",] * 4 + ["inner not memo",] * 4)  #557 (line in Coconut source)
    assert _written(_repeated(4, nonMemoWrites())) == (  #559 (line in Coconut source)
        [0,] * 4, ["inner",] * 4 + ["inner not memo",])  #560 (line in Coconut source)

    env = unIO(emptyEnv(()))  #563 (line in Coconut source)
    assert _written(nonMemoWrites(), env)[1] == ["inner", "inner not memo"]  #564 (line in Coconut source)
    assert _written(pure(1), env) == (1, [])  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writes)  #546 (line in Coconut source)


def test_mapWrites() -> None:  #568 (line in Coconut source)
    loud = _coconut_lambda_partial(mapWrites, _coconut_lambda_partial(mapWriteTree, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))))  #569 (line in Coconut source)
    assert _written(loud(nonMemoWrites())) == (0, ["INNER", "INNER NOT MEMO"])  #570 (line in Coconut source)
    assert _written((seqM)(outerWrite(), loud(outerWrite())))[1] == [  #571 (line in Coconut source)
        "outer1", "inner", "inner", "outer2", "OUTER1", "INNER", "INNER", "OUTER2"]  #572 (line in Coconut source)
    memoized = newMemoWith(nonMemoWrites())  #574 (line in Coconut source)
    assert _written((bind)(memoized, (lambda v: (seqM)(loud(runMemo(v)), runMemo(v)))))[1] == [  #575 (line in Coconut source)
        "INNER", "inner", "INNER NOT MEMO"]  #576 (line in Coconut source)
    assert _written((bind)(memoized, (lambda v: (seqM)(runMemo(v), loud(runMemo(v))))))[1] == [  #578 (line in Coconut source)
        "inner", "INNER", "inner not memo"]  #579 (line in Coconut source)
    assert _written(loud(pure(0))) == (0, [])  #581 (line in Coconut source)
    result, writes = _written(  #582 (line in Coconut source)
        loud(try_((seqM)(nonMemoWrites(), throw(NotFound("exception"))))))  #583 (line in Coconut source)
    assert (result, writes) == (Left(NotFound("exception")), ["INNER", "INNER NOT MEMO"])  #585 (line in Coconut source)
    expected = ["INNER", "INNER NOT MEMO"]  #586 (line in Coconut source)
    assert _written(loud((seqM)(nonMemoWrites(), CountAardvarks("aa"))), exampleEnv()) == (  #587 (line in Coconut source)
        2, expected)  #588 (line in Coconut source)
    assert _written(  #590 (line in Coconut source)
        loud((bind)(CountAardvarks("aa"), (lambda n: fmap(const(n), nonMemoWrites())))),  #591 (line in Coconut source)
        exampleEnv()  #592 (line in Coconut source)
        ) == (2, expected)  #593 (line in Coconut source)


# ParallelTests, and ways of fetching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapWrites)  #568 (line in Coconut source)


class Sleep(_coconut.NamedTuple("Sleep", [("ms", 'int')]), ConcurrentIO[int]):  #599 (line in Coconut source)
    __slots__ = ()  #599 (line in Coconut source)
    _coconut_is_data = True  #599 (line in Coconut source)
    __match_args__ = ('ms',)  #599 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #599 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #599 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #599 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #599 (line in Coconut source)
    def __eq__(self, other):  #599 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #599 (line in Coconut source)
    def __hash__(self):  #599 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #599 (line in Coconut source)
    if not TYPE_CHECKING:  #599 (line in Coconut source)
        ms: int  #599 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #599 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #599 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #599 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #599 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #599 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ms,) = _coconut.data_field_getters(1)  #599 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #599 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #599 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #599 (line in Coconut source)
        __iter_getitem__ = None  #599 (line in Coconut source)

    @_coconut_tco  #600 (line in Coconut source)
    def __performIO__(self) -> IO[int]:  #600 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(threadDelay(self.ms * 1000), pure(self.ms))  #600 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ms',))  #600 (line in Coconut source)

_everyone = threading.Barrier(3)  #603 (line in Coconut source)


class Meet(_coconut.NamedTuple("Meet", [("who", 'int')]), ConcurrentIO[int]):  #606 (line in Coconut source)
    """Waits for the other two."""  #607 (line in Coconut source)
    __slots__ = ()  #606 (line in Coconut source)
    _coconut_is_data = True  #606 (line in Coconut source)
    __match_args__ = ('who',)  #606 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #606 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #606 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #606 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #606 (line in Coconut source)
    def __eq__(self, other):  #606 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #606 (line in Coconut source)
    def __hash__(self):  #606 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #606 (line in Coconut source)
    if not TYPE_CHECKING:  #606 (line in Coconut source)
        who: int  #606 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #606 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #606 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #606 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #606 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #606 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (who,) = _coconut.data_field_getters(1)  #606 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #606 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #606 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #606 (line in Coconut source)
        __iter_getitem__ = None  #606 (line in Coconut source)

    @_coconut_tco  #608 (line in Coconut source)
    def __performIO__(self) -> IO[int]:  #608 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (_everyone.wait(30), self.who)[1])  #608 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('who',))  #608 (line in Coconut source)

@_coconut_tco  #611 (line in Coconut source)
def _sleepEnv() -> Env[T.Any, T.Any]:  #611 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #611 (line in Coconut source)
        (bind)  #613 (line in Coconut source)
        (  #611 (line in Coconut source)
        mkConcurrentIOState,  #612 (line in Coconut source)
        (lambda state: initEnv(stateSet(ConcurrentIO, state, stateEmpty), ()))))  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sleepEnv)  #611 (line in Coconut source)


def test_concurrent() -> None:  #617 (line in Coconut source)
    sleepReturn = lambda x, ms: fmap(const(x), Sleep(ms))  #618 (line in Coconut source)
    assert unIO(runHaxl(_sleepEnv(), Meet(150) + Meet(200) + Meet(100))) == 450  #619 (line in Coconut source)
    assert unIO(runHaxl(  #620 (line in Coconut source)
        _sleepEnv(),  #621 (line in Coconut source)
        (pOr)((pOr)(sleepReturn(False, 5), sleepReturn(False, 10)), sleepReturn(False, 20))  #622 (line in Coconut source)
        )) is False  #623 (line in Coconut source)
    assert unIO(runHaxl(_sleepEnv(), sequence([  #624 (line in Coconut source)
        (pOr)(sleepReturn(False, 10), sleepReturn(False, 11)),  #625 (line in Coconut source)
        (pOr)(sleepReturn(False, 12), sleepReturn(True, 13)),  #626 (line in Coconut source)
        (pOr)(sleepReturn(True, 14), sleepReturn(False, 15)),  #627 (line in Coconut source)
        (pOr)(sleepReturn(True, 16), sleepReturn(True, 17))  #628 (line in Coconut source)
        ]))) == [False, True, True, True]  #629 (line in Coconut source)
    # the first True is enough
    began = time.monotonic()  #631 (line in Coconut source)
    assert (  #632 (line in Coconut source)
        unIO(runHaxl(_sleepEnv(), (pOr)(sleepReturn(True, 3000), sleepReturn(True, 20))))  #633 (line in Coconut source)
        is True)  #634 (line in Coconut source)
    assert time.monotonic() - began < 2  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_concurrent)  #617 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #639 (line in Coconut source)
class Work(DataSource[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #639 (line in Coconut source)
    """Things to work out, whose state is a way of fetching them, given a function."""  #640 (line in Coconut source)

    @staticmethod  #642 (line in Coconut source)
    def __fetch__(state: T.Any, flags: Flags, user: T.Any) -> PerformFetch:  #643 (line in Coconut source)
        return state  #643 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #643 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #643 (line in Coconut source)

class SumTo(_coconut.NamedTuple("SumTo", [("n", 'int')]), Work[int]):  #646 (line in Coconut source)
    __slots__ = ()  #646 (line in Coconut source)
    _coconut_is_data = True  #646 (line in Coconut source)
    __match_args__ = ('n',)  #646 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #646 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #646 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #646 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #646 (line in Coconut source)
    def __eq__(self, other):  #646 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #646 (line in Coconut source)
    def __hash__(self):  #646 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #646 (line in Coconut source)
    if not TYPE_CHECKING:  #646 (line in Coconut source)
        n: int  #646 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #646 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #646 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #646 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #646 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #646 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #646 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #646 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #646 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #646 (line in Coconut source)
        __iter_getitem__ = None  #646 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #646 (line in Coconut source)


@_coconut_tco  #649 (line in Coconut source)
def _answer(req: T.Any) -> IO[int]:  #649 (line in Coconut source)
    if req.n < 0:  #650 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(NotFound(show(req)))  #651 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: sum(range(req.n + 1)))  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #649 (line in Coconut source)


@do  #655 (line in Coconut source)
@_coconut_lazy_annotated  #656 (line in Coconut source)
async def _enqueue(jobs: MVar[T.Any], req: T.Any) -> IO[T.Any]:  #656 (line in Coconut source)
    var = await newEmptyMVar  #657 (line in Coconut source)
    await modifyMVar_(  #658 (line in Coconut source)
        jobs, lambda js: pure([*js, (bind)(tryWithRethrow(_answer(req)), _coconut_partial(putMVar, var))]))  #659 (line in Coconut source)
    return pure(takeMVar(var))  #661 (line in Coconut source)



@_coconut_tco  #664 (line in Coconut source)
def _process(jobs: MVar[T.Any]) -> IO[T.Any]:  #664 (line in Coconut source)
    return _coconut_tail_call_of((bind))(swapMVar(jobs, []), _coconut_partial(mapM_, ident))  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_process)  #664 (line in Coconut source)


_nothing: IO[T.Any] = (asTypeOf)(pure(()), _answer(SumTo(1)))  #667 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #667 (line in Coconut source)
@_coconut_tco  #668 (line in Coconut source)
def _coconut_lambda_3(use: T.Any):  #668 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newMVar([]), use)  #668 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3)  #668 (line in Coconut source)



_withJobs = _coconut_lambda_3  #668 (line in Coconut source)


def test_ways_of_fetching() -> None:  #671 (line in Coconut source)
    ways: _coconut.typing.Sequence[PerformFetch] = [  #672 (line in Coconut source)
        syncFetch(_withJobs, _process, _enqueue),  #673 (line in Coconut source)
        asyncFetch(_withJobs, _process, _enqueue),  #674 (line in Coconut source)
        asyncFetchWithDispatch(_withJobs, _process, const(_nothing), _enqueue),  #675 (line in Coconut source)
        asyncFetchAcquireRelease(  #676 (line in Coconut source)
            newMVar([]), const(_nothing), _process, const(_nothing), _enqueue),  #677 (line in Coconut source)
        backgroundFetchSeq(_coconut_forward_compose(_answer, tryWithRethrow)),  #679 (line in Coconut source)
        backgroundFetchPar(_coconut_forward_compose(_answer, tryWithRethrow)),  #680 (line in Coconut source)
        backgroundFetchAcquireReleaseMVar(  #681 (line in Coconut source)
            newMVar([]),  #682 (line in Coconut source)
            const(_nothing),  #683 (line in Coconut source)
            lambda _, var: void(tryPutMVar(var, ())),  #684 (line in Coconut source)
            _process,  #685 (line in Coconut source)
            _enqueue)]  #686 (line in Coconut source)
    envs = [unIO(initEnv(stateSet(Work, way, stateEmpty), ())) for way in ways]  #689 (line in Coconut source)
    m = (pair)(mapM(SumTo, [1, 10, 100]), try_(SumTo(-1)))  #690 (line in Coconut source)
    expected = ([1, 55, 5050], Left(NotFound("SumTo (-1)")))  #691 (line in Coconut source)
    assert [unIO(runHaxl(env, m)) for env in envs] == [expected,] * len(ways)  #692 (line in Coconut source)
    assert (  #693 (line in Coconut source)
        [unIO(runHaxl(_reporting(env), fmap(sum, mapM(SumTo, [3, 4])))) for env in envs]  #694 (line in Coconut source)
        == [16,] * len(ways))  #695 (line in Coconut source)
    assert [_fetches(env) for env in envs] == [2,] * len(ways)  #697 (line in Coconut source)

    stub = unIO(initEnv(stateSet(Work, stubFetch(_coconut_forward_compose(show, FetchError)), stateEmpty), ()))  #699 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(stub, SumTo(3)))) == FetchError("SumTo 3")  #700 (line in Coconut source)
    missing = unIO(emptyEnv(()))  #701 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(missing, SumTo(3)))) == DataSourceError(  #702 (line in Coconut source)
        "data source not initialized: Work: SumTo 3")  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ways_of_fetching)  #671 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #707 (line in Coconut source)
class Forgetful(DataSource[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #707 (line in Coconut source)
    """A data source that never answers."""  #708 (line in Coconut source)

    @staticmethod  #710 (line in Coconut source)
    @_coconut_tco  #711 (line in Coconut source)
    def __fetch__(state: T.Any, flags: Flags, user: T.Any) -> PerformFetch:  #711 (line in Coconut source)
        return _coconut_tail_call_of(SyncFetch)(const(_nothing))  #712 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #712 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #712 (line in Coconut source)

class Anything(_coconut.collections.namedtuple("Anything", ()), Forgetful[int]):  #715 (line in Coconut source)
    __slots__ = ()  #715 (line in Coconut source)
    _coconut_is_data = True  #715 (line in Coconut source)
    __match_args__ = ()  #715 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #715 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #715 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #715 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #715 (line in Coconut source)
    def __eq__(self, other):  #715 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #715 (line in Coconut source)
    def __hash__(self):  #715 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #715 (line in Coconut source)
    if not TYPE_CHECKING:  #715 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #715 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #715 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #715 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #715 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #715 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #715 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #715 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #715 (line in Coconut source)
        __iter_getitem__ = None  #715 (line in Coconut source)



def test_no_answer() -> None:  #718 (line in Coconut source)
    env = unIO(initEnv(stateSet(Forgetful, (), stateEmpty), ()))  #719 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runHaxl(env, Anything()))), LogicBug)  #720 (line in Coconut source)


# Flags, profiles, and exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_answer)  #718 (line in Coconut source)


def test_flags() -> None:  #726 (line in Coconut source)
    assert show(defaultReportFlags) == "00000"  #727 (line in Coconut source)
    assert show(profilingReportFlags) == "00111"  #728 (line in Coconut source)
    labels = setReportFlag(ReportExceptionLabelStack(), defaultReportFlags)  #729 (line in Coconut source)
    assert reports(ReportProfiling(), labels)  #730 (line in Coconut source)
    assert not reports(  #731 (line in Coconut source)
        ReportExceptionLabelStack(), clearReportFlag(ReportProfiling(), labels))  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_flags)  #726 (line in Coconut source)


def test_profile() -> None:  #736 (line in Coconut source)
    env = exampleEnv()  #737 (line in Coconut source)
    flags = env.flags._replace(report=reduce(  #738 (line in Coconut source)
        flip(setReportFlag),  #739 (line in Coconut source)
        [ReportFetchStats(), ReportFetchStack(), ReportExceptionLabelStack()],  #740 (line in Coconut source)
        defaultReportFlags))  #741 (line in Coconut source)
    profiled = env.with_(flags=flags)  #743 (line in Coconut source)
    m = withLabel(  #744 (line in Coconut source)
        "outer",  #745 (line in Coconut source)
        withLabel("inner", CountAardvarks("a")) + memo("w", _wombats()) + memo(  #746 (line in Coconut source)
            "w", _wombats()))  #747 (line in Coconut source)
    assert unIO(runHaxl(profiled, m)) == 61  #750 (line in Coconut source)
    p = unIO(readIORef(env.profRef))  #751 (line in Coconut source)
    assert p.profileTree == {("MAIN", 0): 0, ("outer", 0): 1, ("inner", 1): 2}  #752 (line in Coconut source)
    assert {key: d.profileLabelHits for key, d in p.profile.items()} == {  #753 (line in Coconut source)
        0: 0, 1: 1, 2: 1}  #754 (line in Coconut source)
    assert len(p.profile[2].profileFetches) == 1  #756 (line in Coconut source)
    assert [m.profileMemoWasCached for m in p.profile[1].profileMemos] == [True, False]  #757 (line in Coconut source)
    calls = [  #758 (line in Coconut source)
        s for s in unIO(readIORef(env.statsRef)).fetches if (isinstance)(s, FetchCall)]  #759 (line in Coconut source)
    assert ['CountAardvarks "a"', ["inner", "outer", "MAIN"]] in [  #761 (line in Coconut source)
        [c.fetchReq, list(c.fetchStack)] for c in calls]  #762 (line in Coconut source)

    exc = raised(  #765 (line in Coconut source)
        lambda: unIO(  #766 (line in Coconut source)
            runHaxl(profiled, withLabel("a", withLabel("b", throw(NotFound("x")))))))  #767 (line in Coconut source)
    assert str(exc) == "x\n  MAIN\n  a\n  b"  #770 (line in Coconut source)
    assert decode(dict[str, T.Any], encode(exc)) == Just({  #771 (line in Coconut source)
        "stack": ["MAIN", "a", "b"],  #772 (line in Coconut source)
        "type": "LogicError",  #773 (line in Coconut source)
        "name": "NotFound",  #774 (line in Coconut source)
        "txt": 'NotFound "x"'})  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_profile)  #736 (line in Coconut source)


def test_exception_kinds() -> None:  #779 (line in Coconut source)
    run = lambda m: unIO(runHaxl(exampleEnv(), m))  #780 (line in Coconut source)
    assert run(catchAny(throw(NotFound("x")), pure(1))) == 1  #781 (line in Coconut source)
    assert run(catchAny(throw(FetchError("x")), pure(1))) == 1  #782 (line in Coconut source)
    assert (  #783 (line in Coconut source)
        raised(lambda: run(catchAny(throw(CriticalError("x")), pure(1))))  #784 (line in Coconut source)
        == CriticalError("x"))  #785 (line in Coconut source)
    @_coconut_tco  #787 (line in Coconut source)
    def _coconut_lambda_4(e: LogicError):  #788 (line in Coconut source)
        return _coconut_tail_call_of(pure)(show(e))  #788 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #787 (line in Coconut source)
        lambda: {"LogicError": lambda: LogicError})  #788 (line in Coconut source)



    assert (  #787 (line in Coconut source)
        run((catch)(throw(EmptyList("x")), (_coconut_lambda_4)))  #788 (line in Coconut source)
        == 'EmptyList "x"')  #789 (line in Coconut source)
    assert raised(lambda: run((bind)(fail("no"), CountAardvarks))) == MonadFail("no")  #791 (line in Coconut source)

    # exceptions of IO can only be caught if they're made into ones that can
    broken = (bind)(GenHaxl(const(Done(1))), (lambda x: pure(x // 0)))  #794 (line in Coconut source)
    assert (  #795 (line in Coconut source)
        (isinstance)(  #797 (line in Coconut source)
        raised(lambda: run(try_((bind)(CountAardvarks("a"), const(broken))))),  #796 (line in Coconut source)
        ZeroDivisionError))  #797 (line in Coconut source)
    assert (  #799 (line in Coconut source)
        (isLeft)(  #801 (line in Coconut source)
        run(try_(unsafeToHaxlException((bind)(CountAardvarks("a"), const(broken)))))))  #800 (line in Coconut source)
    assert run(tryToHaxlException((bind)(CountAardvarks("a"), const(broken)))) == Left(  #803 (line in Coconut source)
        NonHaxlException(repr(raised(lambda: 1 // 0))))  #804 (line in Coconut source)
    assert run(tryToHaxlException(CountAardvarks("a"))) == Right(1)  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exception_kinds)  #779 (line in Coconut source)


def test_fallback_and_uncached() -> None:  #809 (line in Coconut source)
    env = exampleEnv()  #810 (line in Coconut source)
    fallback = DataCacheLookup(  #811 (line in Coconut source)
        lambda req: IO(  #812 (line in Coconut source)
            lambda: Just(Ok(100, Nothing())) if req == CountAardvarks(  #813 (line in Coconut source)
                "known"  #814 (line in Coconut source)
            ) else Nothing()))  #815 (line in Coconut source)
    other = env.with_(dataCacheFetchFallback=Just(fallback))  #818 (line in Coconut source)
    assert unIO(runHaxl(other, CountAardvarks("known") + CountAardvarks("aa"))) == 102  #819 (line in Coconut source)
    assert (  #820 (line in Coconut source)
        unIO(  #821 (line in Coconut source)
            runHaxl(  #822 (line in Coconut source)
                env,  #823 (line in Coconut source)
                uncachedRequest(CountAardvarks("b")) + uncachedRequest(  #824 (line in Coconut source)
                    CountAardvarks("b"))))  #825 (line in Coconut source)
        == 0)  #829 (line in Coconut source)
    assert _fetches(env) == 4  #831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fallback_and_uncached)  #809 (line in Coconut source)


def test_withEnv() -> None:  #834 (line in Coconut source)
    env1 = taoEnv(False)  #835 (line in Coconut source)
    other = env1.with_(userEnv={"A": 4})  #836 (line in Coconut source)
    assert (  #837 (line in Coconut source)
        unIO(runHaxl(env1, (pair)(friendCount(id1), withEnv(other, friendCount(id1)))))  #838 (line in Coconut source)
        == (6, 5))  #839 (line in Coconut source)
    assert unIO((bind)(sanitizeEnv(env1), _coconut_complex_partial(runHaxl, {1: friendCount(id1)}, 2, ()))) == 6  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_withEnv)  #834 (line in Coconut source)


def test_applicative_functions() -> None:  #844 (line in Coconut source)
    run = lambda m: unIO(runHaxl(exampleEnv(), m))  #845 (line in Coconut source)
    assert run(filterM(lambda n: fmap((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), (fmap)(len, ListWombats(n))), [1, 2, 3])) == [  #846 (line in Coconut source)
        2, 3]  #847 (line in Coconut source)
    assert run(forM_([1, 2], ListWombats)) == ()  #849 (line in Coconut source)
    assert run(sequence_([ListWombats(1),])) == ()  #850 (line in Coconut source)
    assert run(andThen(ListWombats(1), CountAardvarks("a"))) == 1  #851 (line in Coconut source)
    assert run(2 * CountAardvarks("aa") - 1) == 3  #852 (line in Coconut source)
    assert run(-CountAardvarks("aa") / 4) == -0.5  #853 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicative_functions)  #844 (line in Coconut source)
