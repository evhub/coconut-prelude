#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa124bbac

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_haxl.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Haxl, most of which are the haxl package's own."""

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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import time  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  #8 (line in Coconut source)
from prelude import *  #8 (line in Coconut source)
_coconut_star_import_0.finish()  #8 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #9 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import swapMVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #10 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Data.Aeson import decode  #14 (line in Coconut source)
from prelude.Data.Aeson import encode  #14 (line in Coconut source)
from prelude.Data.Either import isLeft  #15 (line in Coconut source)
from prelude.Control.Monad import void  #16 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #17 (line in Coconut source)
from prelude.Data.IORef import newIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Haxl.Core")  #18 (line in Coconut source)
from prelude.Haxl.Core import *  #18 (line in Coconut source)
_coconut_star_import_1.finish()  #18 (line in Coconut source)
from prelude.Haxl.Core import testReportFlag as reports  #19 (line in Coconut source)
from prelude.Haxl.Core.Monad import Done  #20 (line in Coconut source)
from prelude.Haxl.Core.Parallel import biselect  #21 (line in Coconut source)
from prelude.Haxl.DataSource.ConcurrentIO import ConcurrentIO  #22 (line in Coconut source)
from prelude.Haxl.DataSource.ConcurrentIO import ConcurrentIOState  #22 (line in Coconut source)
from prelude.Haxl.DataSource.ConcurrentIO import mkConcurrentIOState  #22 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Haxl.Prelude")  #25 (line in Coconut source)
from prelude.Haxl.Prelude import *  #25 (line in Coconut source)
_coconut_star_import_2.finish()  #25 (line in Coconut source)
from prelude.Haxl.Prelude import _coconut_op_U2e_U3e  #26 (line in Coconut source)
from prelude.Haxl.Prelude import _coconut_op_U2e_U3d_U3d  #26 (line in Coconut source)
from prelude.Haxl.Prelude import _coconut_op_U2e_U26_U26  #26 (line in Coconut source)
from prelude.Haxl.Prelude import _coconut_op_U2e_U7c_U7c  #26 (line in Coconut source)
from prelude.Haxl.Prelude import _coconut_op_U2e_U2b_U2b  #27 (line in Coconut source)
from prelude.tests.helpers import raised  #28 (line in Coconut source)


testReportFlag = None  # NOQA (pytest would take it for a test)  #31 (line in Coconut source)


# The data sources of haxl's tests:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #37 (line in Coconut source)
class ExampleReq(DataSource[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
    """An example of a data source."""  #38 (line in Coconut source)

    @staticmethod  #40 (line in Coconut source)
    def __dataSourceName__() -> str:  #41 (line in Coconut source)
        return "ExampleDataSource"  #41 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def __fetch__(state: T.Any, flags: Flags, user: T.Any) -> PerformFetch:  #44 (line in Coconut source)
        return _coconut_tail_call_of(SyncFetch)(_coconut_partial(mapM_, _fetch1))  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __classifyFailure__(  #48 (line in Coconut source)
        user: T.Any,  #49 (line in Coconut source)
        req: T.Any,  #50 (line in Coconut source)
        exc: BaseException  #51 (line in Coconut source)
        ) -> FailureClassification:  #52 (line in Coconut source)
        if (isinstance)(exc, NotFound):  #53 (line in Coconut source)
            return _coconut_tail_call_of(IgnoredForStatsFailure)()  #53 (line in Coconut source)
        return _coconut_tail_call_of(StandardFailure)()  #53 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #53 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)

class CountAardvarks(_coconut.NamedTuple("CountAardvarks", [("text", 'str')]), ExampleReq[int]):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('text',)  #56 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        text: str  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #56 (line in Coconut source)
_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #57 (line in Coconut source)
class ListWombats(_coconut.NamedTuple("ListWombats", [("n", 'int')]), ExampleReq[_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0]]):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('n',)  #57 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        n: int  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #57 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def _fetch1(fetch: BlockedFetch[T.Any]) -> IO[Unit]:  #60 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #63 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #63 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, CountAardvarks)  #63 (line in Coconut source)
            assert _coconut_case_item_0.text == "BANG"  #63 (line in Coconut source)
            return throwIO(ValueError("BANG"))  #63 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #64 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #64 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, CountAardvarks)  #64 (line in Coconut source)
            assert _coconut_case_item_1.text == "BANG2"  #64 (line in Coconut source)
            _coconut_case_var_0 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[1]  #64 (line in Coconut source)
            return (bind)(putSuccess(_coconut_case_var_0, 1), const(throwIO(ValueError("BANG2"))))  #65 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #66 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #66 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, CountAardvarks)  #66 (line in Coconut source)
            assert _coconut_case_item_2.text == "BANG3"  #66 (line in Coconut source)
            return throwIO(ThreadKilled())  #66 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #67 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #67 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, CountAardvarks)  #67 (line in Coconut source)
            assert _coconut_case_item_3.text == "BANG4"  #67 (line in Coconut source)
            _coconut_case_var_1 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[1]  #67 (line in Coconut source)
            return putFailure(_coconut_case_var_1, NotFound("BANG4"))  #67 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #68 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #68 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, CountAardvarks)  #68 (line in Coconut source)
            text = _coconut_case_item_4.text  #68 (line in Coconut source)
            _coconut_case_var_2 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[1]  #68 (line in Coconut source)
            return putSuccess(_coconut_case_var_2, text.count("a"))  #68 (line in Coconut source)
        if _coconut.isinstance(fetch, BlockedFetch) and _coconut.bool():  #69 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[0]  #69 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, ListWombats)  #69 (line in Coconut source)
            n = _coconut_case_item_5.n  #69 (line in Coconut source)
            _coconut_case_var_3 = _coconut.data_fields_tuple(_coconut.fields_of(BlockedFetch)(fetch))[1]  #69 (line in Coconut source)
            return (putFailure(_coconut_case_var_3, FetchError("too large")) if n > 999999  #70 (line in Coconut source)
                else putSuccess(_coconut_case_var_3, list(range(1, n + 1))))  #71 (line in Coconut source)
        if _coconut.bool():  #73 (line in Coconut source)
            raise _coconut.NotImplementedError  #73 (line in Coconut source)
        raise _coconut.NotImplementedError  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('1 fetch', {"fetch": 'BlockedFetch[T.Any]', "return": 'IO[Unit]'})  #60 (line in Coconut source)
    def _fetch1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        # (data sources shouldn't throw exceptions, but if they do, their requests get them)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, BlockedFetch):  #63 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #63 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, CountAardvarks):  #63 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, CountAardvarks, 'CountAardvarks', 1)  #63 (line in Coconut source)
                            if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == "BANG"):  #63 (line in Coconut source)
                                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(ValueError("BANG"))  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if not TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], BlockedFetch)) if _coconut_match_args_len == 1 else False  #64 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #64 (line in Coconut source)
                if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, BlockedFetch):  #64 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #64 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #64 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_5[1]  #64 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, CountAardvarks):  #64 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, CountAardvarks, 'CountAardvarks', 1)  #64 (line in Coconut source)
                                if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[0] == "BANG2"):  #64 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                        _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    var = _coconut_match_set_name_var  #64 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(putSuccess(var, 1), const(throwIO(ValueError("BANG2"))))  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #66 (line in Coconut source)
                if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, BlockedFetch):  #66 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #66 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #66 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, CountAardvarks):  #66 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, CountAardvarks, 'CountAardvarks', 1)  #66 (line in Coconut source)
                                if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_11[0] == "BANG3"):  #66 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                        _coconut_match_check_0 = True  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)

                    return _coconut_tail_call_of(throwIO)(ThreadKilled())  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #67 (line in Coconut source)
                if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #67 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, BlockedFetch):  #67 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #67 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13[0]  #67 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_13[1]  #67 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_14, CountAardvarks):  #67 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, CountAardvarks, 'CountAardvarks', 1)  #67 (line in Coconut source)
                                if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_15[0] == "BANG4"):  #67 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                        _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    var = _coconut_match_set_name_var  #67 (line in Coconut source)

                    return _coconut_tail_call_of(putFailure)(var, NotFound("BANG4"))  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #68 (line in Coconut source)
                if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #68 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, BlockedFetch):  #68 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #68 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_17[0]  #68 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_17[1]  #68 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_18, CountAardvarks):  #68 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, CountAardvarks, 'CountAardvarks', 1)  #68 (line in Coconut source)
                                if _coconut_match_temp_19 is not None:  #68 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_19[0]  #68 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                        _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    text = _coconut_match_set_name_text  #68 (line in Coconut source)
                    var = _coconut_match_set_name_var  #68 (line in Coconut source)

                    return _coconut_tail_call_of(putSuccess)(var, text.count("a"))  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #69 (line in Coconut source)
                if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #69 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, BlockedFetch):  #69 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #69 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21[0]  #69 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_21[1]  #69 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_22, ListWombats):  #69 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, ListWombats, 'ListWombats', 1)  #69 (line in Coconut source)
                                if _coconut_match_temp_23 is not None:  #69 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_23[0]  #69 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                        _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    n = _coconut_match_set_name_n  #69 (line in Coconut source)
                    var = _coconut_match_set_name_var  #69 (line in Coconut source)

                    if n > 999999:  #70 (line in Coconut source)
                        return _coconut_tail_call_of(putFailure)(var, FetchError("too large"))  #70 (line in Coconut source)
                    return _coconut_tail_call_of(putSuccess)(var, list(range(1, n + 1)))  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)

                raise ValueError(fetch)  #74 (line in Coconut source)



        if _coconut_match_check_0 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fetch1', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




@_coconut_tco  #77 (line in Coconut source)
def exampleEnv() -> Env[Unit, T.Any]:  #77 (line in Coconut source)
    env = unIO(initEnv(stateSet(ExampleReq, (), stateEmpty), ()))  #78 (line in Coconut source)
    return _coconut_tail_call_of(_reporting)(env)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exampleEnv)  #77 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _reporting(env: Env[T.Any, T.Any]) -> Env[T.Any, T.Any]:  #82 (line in Coconut source)
    return _coconut_tail_call_of(env.with_)(  #82 (line in Coconut source)
        flags=Flags(report=setReportFlag(ReportFetchStats(), defaultReportFlags)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reporting)  #82 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #87 (line in Coconut source)
class TAOReq(DataSource[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #87 (line in Coconut source)
    """A graph of friends, that's fetched in the background if its state is True."""  #88 (line in Coconut source)

    @staticmethod  #90 (line in Coconut source)
    def __dataSourceName__() -> str:  #91 (line in Coconut source)
        return "MockTAO"  #91 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __fetch__(state: bool, flags: Flags, user: T.Any) -> PerformFetch:  #94 (line in Coconut source)
        if state:  #95 (line in Coconut source)
            return _coconut_tail_call_of(backgroundFetchSeq)(lambda req: IO(lambda: _friends(req)))  #95 (line in Coconut source)
        return _coconut_tail_call_of(SyncFetch)(_coconut_lambda_partial(mapM_, lambda f: putResult(f.result, _friends(f.req))))  #96 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #94 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

_coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #100 (line in Coconut source)
class FriendsOf(_coconut.NamedTuple("FriendsOf", [("user", 'int')]), TAOReq[_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_1]]):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('user',)  #100 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #100 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #100 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        user: int  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (user,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('user',))  #100 (line in Coconut source)

_FRIENDS = {  #102 (line in Coconut source)
    1: list(range(5, 11)),  #103 (line in Coconut source)
    2: list(range(7, 13)),  #104 (line in Coconut source)
    3: list(range(10, 16)),  #105 (line in Coconut source)
    4: list(range(15, 20))}  #106 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def _friends(req: FriendsOf) -> Either[BaseException, _coconut.typing.Sequence[int]]:  #110 (line in Coconut source)
    if req.user in _FRIENDS:  #111 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_FRIENDS[req.user])  #111 (line in Coconut source)
    return _coconut_tail_call_of(except_)(NotFound(show(req)))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_friends)  #110 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def taoEnv(future: bool) -> Env[T.Any, T.Any]:  #115 (line in Coconut source)
    return _coconut_tail_call_of(_reporting)(unIO(initEnv(  #115 (line in Coconut source)
        stateSet(ConcurrentIO, ConcurrentIOState(), stateSet(TAOReq, future, stateEmpty)),  #116 (line in Coconut source)
        {"A": 1, "B": 2, "C": 3, "D": 4})))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taoEnv)  #115 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def lookupInput(name: str) -> GenHaxl[T.Any, T.Any, int]:  #121 (line in Coconut source)
    return _coconut_tail_call_of(env)(_coconut_attritemgetter('userEnv', (False, (name))))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupInput)  #121 (line in Coconut source)


id1 = lookupInput("A")  #124 (line in Coconut source)
id2 = lookupInput("B")  #125 (line in Coconut source)
id3 = lookupInput("C")  #126 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def friendCount(user: T.Any) -> GenHaxl[T.Any, T.Any, int]:  #129 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #129 (line in Coconut source)
        len, (bind)(user, FriendsOf))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(friendCount)  #129 (line in Coconut source)


@do  #134 (line in Coconut source)
async def batching1() -> GenHaxl[T.Any, T.Any, int]:  #135 (line in Coconut source)
    a = await id1  #136 (line in Coconut source)
    b = await id2  #137 (line in Coconut source)
    return fmap(len, liftA2((_coconut.operator.add), FriendsOf(a), FriendsOf(b)))  #138 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(batching1)  #134 (line in Coconut source)


@do  #141 (line in Coconut source)
async def batching2() -> GenHaxl[T.Any, T.Any, int]:  #142 (line in Coconut source)
    a = await id1  #143 (line in Coconut source)
    b = await id2  #144 (line in Coconut source)
    fs = await mapM(FriendsOf, [a, b])  #145 (line in Coconut source)
    return pure(sum(map(len, fs)))  #146 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(batching2)  #141 (line in Coconut source)


batching3 = fmap(len, (_coconut_op_U2e_U2b_U2b)(((bind)(id1, FriendsOf)), ((bind)(id2, FriendsOf))))  #149 (line in Coconut source)
batching4 = friendCount(id1) + friendCount(id2)  #150 (line in Coconut source)
batching5 = ifThenElse((_coconut_op_U2e_U3e)(friendCount(id1), friendCount(id2)), pure(1), pure(2))  #151 (line in Coconut source)
batching7 = ifThenElse((_coconut_op_U2e_U3e)(  #152 (line in Coconut source)
    friendCount(id1), 0), friendCount(id1) + friendCount(id2), pure(0))  #153 (line in Coconut source)
batching8 = ifThenElse(  #155 (line in Coconut source)
    (_coconut_op_U2e_U7c_U7c)(((_coconut_op_U2e_U3d_U3d)(friendCount(id3), 0)), ((_coconut_op_U2e_U26_U26)(((_coconut_op_U2e_U3e)(friendCount(id1), 0)), ((_coconut_op_U2e_U3e)(friendCount(id2), 0))))),  #156 (line in Coconut source)
    friendCount(id1) + friendCount(id2),  #157 (line in Coconut source)
    pure(0))  #158 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _fetches(env: Env[T.Any, T.Any]) -> int:  #162 (line in Coconut source)
    return _coconut_tail_call_of(numFetches)(unIO(readIORef(env.statsRef)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fetches)  #162 (line in Coconut source)


@pytest.mark.parametrize("future", [False, True])  #165 (line in Coconut source)
def test_batching(future) -> None:  #166 (line in Coconut source)
    batchings = [  #167 (line in Coconut source)
        batching1(), batching2(), batching3, batching4, batching5,  #168 (line in Coconut source)
        sequence([batching1(), batching2(), batching3, batching4, batching5]),  #169 (line in Coconut source)
        batching7, batching8,  #170 (line in Coconut source)
        (seqM)(((bind)(id1, FriendsOf)), friendCount(id2))]  #171 (line in Coconut source)
    envs = [taoEnv(future) for _ in batchings]  #173 (line in Coconut source)
    assert [unIO(runHaxl(env, b)) for env, b in zip(envs, batchings)] == [  #174 (line in Coconut source)
        12, 12, 12, 12, 2, [12, 12, 12, 12, 2], 12, 12, 6]  #175 (line in Coconut source)
    # (that is what needs one after another: 8 looks at friends of C before anything else)
    if not future:  #178 (line in Coconut source)
        assert [  #179 (line in Coconut source)
            len([  #180 (line in Coconut source)
                    s  #182 (line in Coconut source)
                    for s in unIO(readIORef(env.statsRef)).fetches  #183 (line in Coconut source)
                    if (isinstance)(s, FetchBatch)])  #184 (line in Coconut source)
            for env in envs  #187 (line in Coconut source)
            ] == [1, 1, 1, 1, 1, 1, 2, 3, 2]  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_batching)  #165 (line in Coconut source)


@pytest.mark.parametrize("future", [False, True])  #191 (line in Coconut source)
def test_caching(future) -> None:  #192 (line in Coconut source)
    nf = friendCount  #193 (line in Coconut source)
    cases = [  #194 (line in Coconut source)
        nf(id1) + nf(id2) + nf(id3) + nf(id3),  #195 (line in Coconut source)
        ifThenElse((_coconut_op_U2e_U3e)(nf(id1), 0), nf(id2) + nf(id3), pure(0)),  #196 (line in Coconut source)
        ifThenElse((_coconut_op_U2e_U3e)(nf(id1), 0), nf(id1) + nf(id2) + nf(id3), pure(0))]  #197 (line in Coconut source)
    envs = [taoEnv(future) for _ in cases]  #199 (line in Coconut source)
    assert [unIO(runHaxl(env, m)) for env, m in zip(envs, cases)] == [24, 12, 18]  #200 (line in Coconut source)
    assert [_fetches(env) for env in envs] == [3, 3, 3]  #201 (line in Coconut source)

    # the caches can be used again, for another environment, even without a data source
    old = envs[0]  #204 (line in Coconut source)
    new = unIO(initEnvWithData(stateEmpty, old.userEnv, caches(old)))  #205 (line in Coconut source)
    assert unIO(readIORef(new.callIdRef)) > 0  #206 (line in Coconut source)
    assert unIO(runHaxl(new, batching7)) == 12  #207 (line in Coconut source)

    # and without caching, things are fetched again
    forgetful = taoEnv(future)  #210 (line in Coconut source)
    assert unIO(runHaxl(  #211 (line in Coconut source)
        forgetful.with_(flags=forgetful.flags._replace(caching=0)), cases[2]  #212 (line in Coconut source)
        )) == 18  #213 (line in Coconut source)
    assert _fetches(forgetful) == 4  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_caching)  #191 (line in Coconut source)


@pytest.mark.parametrize("future", [False, True])  #217 (line in Coconut source)
def test_exceptions(future) -> None:  #218 (line in Coconut source)
    run = lambda m: unIO(runHaxl(taoEnv(future), m))  #219 (line in Coconut source)
    assert run(withDefault([], FriendsOf(101))) == []  #220 (line in Coconut source)
    assert run(  #221 (line in Coconut source)
        liftA2((_coconut.operator.add), withDefault([], FriendsOf(101)), withDefault([], FriendsOf(2)))  #222 (line in Coconut source)
        ) == [7, 8, 9, 10, 11, 12]  #223 (line in Coconut source)
    assert raised(lambda: run(FriendsOf(101))) == NotFound("FriendsOf 101")  #224 (line in Coconut source)

    # which exception comes out doesn't depend on what has been fetched already
    m = try_(sequence([  #227 (line in Coconut source)
        (bind)(((bind)(id1, FriendsOf)), const(throw(NotFound("xxx")))),  #228 (line in Coconut source)
        throw(NotFound("yyy"))])  #229 (line in Coconut source)
        , NotFound)  #230 (line in Coconut source)
    env = taoEnv(future)  #231 (line in Coconut source)
    assert unIO(runHaxl(env, m)) == Left(NotFound("xxx"))  #232 (line in Coconut source)
    assert unIO(runHaxl(env, m)) == Left(NotFound("xxx"))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions)  #217 (line in Coconut source)


@pytest.mark.parametrize("future", [False, True])  #236 (line in Coconut source)
def test_pOr_pAnd(future) -> None:  #237 (line in Coconut source)
    env = taoEnv(future)  #238 (line in Coconut source)
    run = lambda m: unIO(runHaxl(env, m))  #239 (line in Coconut source)
    bools = [False, True]  #240 (line in Coconut source)
    pairs = [(x, y) for x in bools for y in bools]  #241 (line in Coconut source)
    assert [run((pOr)(pure(x), pure(y))) for x, y in pairs] == [False, True, True, True]  #242 (line in Coconut source)
    assert [run((pAnd)(pure(x), pure(y))) for x, y in pairs] == [False, False, False, True]  #243 (line in Coconut source)

    foo = NotFound("foo")  #245 (line in Coconut source)
    cases = [(pOr, True), (pAnd, False)]  #246 (line in Coconut source)
    assert [run(try_((op)(pure(x), throw(foo)))) for op, x in cases] == [  #247 (line in Coconut source)
        Right(True), Right(False)]  #248 (line in Coconut source)
    assert [run(try_((op)(throw(foo), pure(x)))) for op, x in cases] == [Left(foo),] * 2  #250 (line in Coconut source)

    # if one of them has to wait, the other can be what decides
    late = lambda n: (bind)(FriendsOf(n), const(throw(foo)))  #253 (line in Coconut source)
    assert [run(try_((op)(late(1), pure(x)))) for op, x in cases] == [  #254 (line in Coconut source)
        Right(True), Right(False)]  #255 (line in Coconut source)
    run(FriendsOf(1))  #257 (line in Coconut source)
    assert [run(try_((op)(late(1), pure(x)))) for op, x in cases] == [Left(foo),] * 2  #258 (line in Coconut source)
    assert [run(try_((op)(late(2), pure(not x)))) for op, x in cases] == [Left(foo),] * 2  #259 (line in Coconut source)

    assert (  #261 (line in Coconut source)
        run(biselect(pure(Right(1)), (bind)(FriendsOf(3), (lambda xs: pure(Right(len(xs)))))))  #262 (line in Coconut source)
        == Right((1, 6)))  #263 (line in Coconut source)
    assert (  #265 (line in Coconut source)
        run(biselect((bind)(FriendsOf(4), const(pure(Right(1)))), pure(Left("no"))))  #266 (line in Coconut source)
        == Left("no"))  #267 (line in Coconut source)
    assert (isinstance)(run(unsafeChooseFirst(FriendsOf(4), pure(3))), (Left, Right))  #269 (line in Coconut source)
    assert run(unsafeChooseFirst(pure(2), pure(3))) == Left(2)  #270 (line in Coconut source)


# TestExampleDataSource:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pOr_pAnd)  #236 (line in Coconut source)


def test_example() -> None:  #276 (line in Coconut source)
    env = exampleEnv()  #277 (line in Coconut source)
    assert unIO(runHaxl(env, CountAardvarks("abcabc") + fmap(len, ListWombats(3)))) == 5  #278 (line in Coconut source)
    (stats,) = unIO(readIORef(env.statsRef)).fetches  #279 (line in Coconut source)
    assert (isinstance)(stats, FetchBatch)  #280 (line in Coconut source)
    assert (stats.fetchDataSource, stats.fetchBatchSize) == ("ExampleDataSource", 2)  #281 (line in Coconut source)
    assert len(stats.fetchIds) == 2  #282 (line in Coconut source)
    assert ppStats(unIO(readIORef(env.statsRef))).startswith("[")  #283 (line in Coconut source)
    assert "1 - ExampleDataSource: 2 fetches (" in ppStats(unIO(readIORef(env.statsRef)))  #284 (line in Coconut source)
    assert '"datasource":"ExampleDataSource"' in str(encode(stats))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_example)  #276 (line in Coconut source)


def test_order() -> None:  #288 (line in Coconut source)
    env = exampleEnv()  #289 (line in Coconut source)
    ref = unIO(newIORef([]))  #290 (line in Coconut source)
    tick = lambda n: unsafeLiftIO(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [n,]}, 2, ()))))  #291 (line in Coconut source)

    @do  #293 (line in Coconut source)
    async def left() -> GenHaxl[T.Any, T.Any, int]:  #294 (line in Coconut source)
        await tick(1)  #295 (line in Coconut source)
        r = await CountAardvarks("abcabc")  #296 (line in Coconut source)
        await tick(2)  #297 (line in Coconut source)
        return pure(r)  #298 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(left, None, lambda: {"GenHaxl": lambda: GenHaxl, "T": lambda: T, "int": lambda: int})  #293 (line in Coconut source)


    @do  #300 (line in Coconut source)
    async def right() -> GenHaxl[T.Any, T.Any, int]:  #301 (line in Coconut source)
        await tick(3)  #302 (line in Coconut source)
        r = await ListWombats(3)  #303 (line in Coconut source)
        await tick(4)  #304 (line in Coconut source)
        return pure(len(r))  #305 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right, None, lambda: {"GenHaxl": lambda: GenHaxl, "T": lambda: T, "int": lambda: int})  #300 (line in Coconut source)


    assert unIO(runHaxl(env, left() + right())) == 5  #307 (line in Coconut source)
    assert unIO(readIORef(ref)) == [1, 3, 2, 4]  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_order)  #288 (line in Coconut source)


def test_cacheRequest() -> None:  #311 (line in Coconut source)
    env = exampleEnv()  #312 (line in Coconut source)

    @do  #314 (line in Coconut source)
    async def known() -> GenHaxl[T.Any, T.Any, int]:  #315 (line in Coconut source)
        await cacheRequest(CountAardvarks("xxx"), Right(3))  #316 (line in Coconut source)
        await cacheRequest(ListWombats(1000000), Right([1, 2, 3]))  #317 (line in Coconut source)
        return CountAardvarks("xxx") + fmap(len, ListWombats(1000000))  #318 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(known, None, lambda: {"GenHaxl": lambda: GenHaxl, "T": lambda: T, "int": lambda: int})  #314 (line in Coconut source)


    assert unIO(runHaxl(env, known())) == 6  #320 (line in Coconut source)
    failing = (  #321 (line in Coconut source)
        (seqM)(  #323 (line in Coconut source)
        cacheRequest(CountAardvarks("yyy"), except_(NotFound("yyy"))),  #322 (line in Coconut source)
        CountAardvarks("yyy")))  #323 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(env, failing))) == NotFound("yyy")  #325 (line in Coconut source)
    assert raised(  #326 (line in Coconut source)
        lambda: unIO(runHaxl(env, cacheRequest(CountAardvarks("xxx"), Right(4))))  #327 (line in Coconut source)
        ) == DataSourceError("cacheRequest: request is already in the cache")  #328 (line in Coconut source)
    assert unIO(runHaxl(env,  #329 (line in Coconut source)
        (seqM)(dupableCacheRequest(CountAardvarks("xxx"), Right(4)), CountAardvarks("xxx"))  #330 (line in Coconut source)
        )) == 4  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cacheRequest)  #311 (line in Coconut source)


@do  #334 (line in Coconut source)
async def _wombats() -> GenHaxl[T.Any, T.Any, int]:  #335 (line in Coconut source)
    a = await ListWombats(10)  #336 (line in Coconut source)
    b = await ListWombats(20)  #337 (line in Coconut source)
    return pure(len(a) + len(b))  #338 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wombats)  #334 (line in Coconut source)


@pytest.mark.parametrize("cached", [cachedComputation, memo])  #341 (line in Coconut source)
def test_cachedComputation(cached, capsys) -> None:  #342 (line in Coconut source)
    env = exampleEnv()  #343 (line in Coconut source)
    x = cached(CountAardvarks("ababa"), _wombats())  #344 (line in Coconut source)
    tracing = env.with_(flags=env.flags._replace(trace=3))  #345 (line in Coconut source)
    assert unIO(runHaxl(tracing, x + x + CountAardvarks("baba"))) == 62  #346 (line in Coconut source)
    assert _fetches(env) == 3  #347 (line in Coconut source)
    assert "Batch data fetch round: 2 ExampleDataSource sync" in capsys.readouterr().out  #348 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(env, preCacheComputation(CountAardvarks("ababa"), pure(1))))) == (  #349 (line in Coconut source)
        InvalidParameter("preCacheComputation: key is already cached")  #350 (line in Coconut source)
        if cached is cachedComputation  #351 (line in Coconut source)
        else None)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cachedComputation)  #341 (line in Coconut source)


def test_cacheResult() -> None:  #356 (line in Coconut source)
    env = exampleEnv()  #357 (line in Coconut source)
    ref = unIO(newIORef(0))  #358 (line in Coconut source)
    request = cacheResult(  #359 (line in Coconut source)
        CountAardvarks("ababa"), (seqM)(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), readIORef(ref)))  #360 (line in Coconut source)
    assert unIO(runHaxl(env, request + request)) == 2  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cacheResult)  #356 (line in Coconut source)


def test_failures() -> None:  #365 (line in Coconut source)
    env = exampleEnv()  #366 (line in Coconut source)
    m = try_(liftA2((_coconut.operator.add), ListWombats(1000000), ListWombats(1000001)), FetchError)  #367 (line in Coconut source)
    assert unIO(runHaxl(env, m)) == Left(FetchError("too large"))  #368 (line in Coconut source)
    assert [  #369 (line in Coconut source)
        s.fetchFailures for s in unIO(readIORef(env.statsRef)).fetches  #370 (line in Coconut source)
        if (isinstance)(s, FetchBatch)] == [2,]  #371 (line in Coconut source)
    unIO(runHaxl(env, try_(CountAardvarks("BANG4"))))  #373 (line in Coconut source)
    (last, *_) = unIO(readIORef(env.statsRef)).fetches  #374 (line in Coconut source)
    assert (  #375 (line in Coconut source)
        (isinstance)(last, FetchBatch)  #376 (line in Coconut source)
        and (last.fetchFailures, last.fetchIgnoredFailures) == (0, 1))  #377 (line in Coconut source)

    results = [unIO(runHaxl(env, try_(CountAardvarks(s)))) for s in ("BANG", "BANG2")]  #380 (line in Coconut source)
    assert [repr(r.x) for r in results] == ["ValueError('BANG')", "ValueError('BANG2')"]  #381 (line in Coconut source)

    # an asynchronous exception isn't caught
    killed = try_(fmap(len, ListWombats(100)) + CountAardvarks("BANG3"))  #384 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runHaxl(exampleEnv(), killed))), ThreadKilled)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures)  #365 (line in Coconut source)


def test_dumpCache() -> None:  #388 (line in Coconut source)
    env = exampleEnv()  #389 (line in Coconut source)
    unIO(  #390 (line in Coconut source)
        runHaxl(  #391 (line in Coconut source)
            env,  #392 (line in Coconut source)
            (seqM)(try_(CountAardvarks("BANG4")),  #393 (line in Coconut source)
                ((pair)(CountAardvarks("xaxaxa"), ListWombats(3))))))  #394 (line in Coconut source)
    assert sorted(unIO(runHaxl(env, dumpCacheAsHaskell)).splitlines()) == [  #398 (line in Coconut source)
        '  cacheRequest (CountAardvarks "BANG4") (except (NotFound "BANG4"))',  #399 (line in Coconut source)
        '  cacheRequest (CountAardvarks "xaxaxa") (Right (3))',  #400 (line in Coconut source)
        "  cacheRequest (ListWombats 3) (Right ([1,2,3]))",  #401 (line in Coconut source)
        "loadCache :: GenHaxl u w ()",  #402 (line in Coconut source)
        "loadCache = do"]  #403 (line in Coconut source)
    program = unIO(runHaxl(env, dumpCacheAsCoconut))  #405 (line in Coconut source)
    load = exec_(program)["loadCache"]  #406 (line in Coconut source)
    empty = unIO(emptyEnv(()))  #407 (line in Coconut source)
    unIO(runHaxl(empty, load()))  #408 (line in Coconut source)
    assert (  #409 (line in Coconut source)
        unIO(runHaxl(empty, CountAardvarks("xaxaxa") + fmap(len, ListWombats(3)))) == 6)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dumpCache)  #388 (line in Coconut source)


def exec_(program: str) -> dict[str, T.Any]:  #414 (line in Coconut source)
    api = pytest.importorskip("coconut.api")  #415 (line in Coconut source)
    state = api.get_state(False)  #416 (line in Coconut source)
    api.setup(state=state, target="sys")  #417 (line in Coconut source)
    scope = globals() | {}  #418 (line in Coconut source)
    exec(api.parse(program, "lenient", state), scope)  #419 (line in Coconut source)
    return scope  #420 (line in Coconut source)


# MemoizationTests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exec_)  #414 (line in Coconut source)


@do  #426 (line in Coconut source)
async def _twice(m: T.Any) -> GenHaxl[T.Any, T.Any, T.Any]:  #427 (line in Coconut source)
    x = await m  #428 (line in Coconut source)
    y = await m  #429 (line in Coconut source)
    return pure((x, y))  #430 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_twice)  #426 (line in Coconut source)


def test_memo() -> None:  #433 (line in Coconut source)
    env = exampleEnv()  #434 (line in Coconut source)
    wombats = unIO(runHaxl(env, ListWombats(100)))  #435 (line in Coconut source)
    twice = lambda memoVar: _twice(runMemo(memoVar))  #436 (line in Coconut source)
    assert unIO(runHaxl(env, (bind)(newMemoWith(ListWombats(100)), twice))) == (  #437 (line in Coconut source)
        wombats, wombats)  #438 (line in Coconut source)

    ref = unIO(newIORef(0))  #441 (line in Coconut source)
    impure = unsafeLiftIO((seqM)(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), readIORef(ref)))  #442 (line in Coconut source)
    assert unIO(runHaxl(env, (bind)(newMemoWith(impure), twice))) == (1, 1)  #443 (line in Coconut source)
    assert unIO(runHaxl(env, (bind)(memoize(impure), _twice))) == (2, 2)  #444 (line in Coconut source)

    @do  #446 (line in Coconut source)
    async def dependent() -> GenHaxl[T.Any, T.Any, int]:  #447 (line in Coconut source)
        f = await newMemo  #448 (line in Coconut source)
        g = await newMemo  #449 (line in Coconut source)
        await prepareMemo(f, pure(42))  #450 (line in Coconut source)
        await prepareMemo(g, fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), runMemo(f)))  #451 (line in Coconut source)
        a = await runMemo(f)  #452 (line in Coconut source)
        b = await runMemo(g)  #453 (line in Coconut source)
        return pure(a + b)  #454 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(dependent, None, lambda: {"GenHaxl": lambda: GenHaxl, "T": lambda: T, "int": lambda: int})  #446 (line in Coconut source)


    assert unIO(runHaxl(env, dependent())) == 85  #456 (line in Coconut source)
    assert raised(  #457 (line in Coconut source)
        lambda: unIO(runHaxl(env, (bind)(newMemo, runMemo)))  #458 (line in Coconut source)
        ) == CriticalError("Attempting to run empty memo.")  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_memo)  #433 (line in Coconut source)


def test_memoize_functions() -> None:  #462 (line in Coconut source)
    env = exampleEnv()  #463 (line in Coconut source)
    ref = unIO(newIORef([]))  #464 (line in Coconut source)

    @_coconut_tco  #466 (line in Coconut source)
    def noted(*args):  #466 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(unsafeLiftIO(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [args,]}, 2, ())))), pure(sum(args)))  #467 (line in Coconut source)


    @do  #469 (line in Coconut source)
    async def both() -> GenHaxl[T.Any, T.Any, T.Any]:  #470 (line in Coconut source)
        f = await memoize1(noted)  #471 (line in Coconut source)
        g = await memoize2(noted)  #472 (line in Coconut source)
        return sequence([f(1), f(2), f(1), g(1, 2), g(2, 1), g(1, 2)])  #473 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"GenHaxl": lambda: GenHaxl, "T": lambda: T})  #469 (line in Coconut source)


    assert unIO(runHaxl(env, both())) == [1, 2, 1, 3, 3, 3]  #475 (line in Coconut source)
    assert unIO(readIORef(ref)) == [(1,), (2,), (1, 2), (2, 1)]  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_memoize_functions)  #462 (line in Coconut source)


def test_deep() -> None:  #479 (line in Coconut source)
    env = exampleEnv()  #480 (line in Coconut source)
    # a memoized function that needs itself, many times
    known = lambda x: GenHaxl(const(Done(x)))  #482 (line in Coconut source)
    fib = lambda n: known(n) if n < 2 else memo(("fib", n), fib(n - 1) + fib(n - 2))  #483 (line in Coconut source)
    @_coconut_tco  #484 (line in Coconut source)
    def _coconut_lambda_0(n: int):  #484 (line in Coconut source)
        return _coconut_tail_call_of((bind))(known(1), const(fib(n)))  #484 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #484 (line in Coconut source)



    lazily = _coconut_lambda_0  #484 (line in Coconut source)
    assert unIO(runHaxl(env, lazily(20))) == 6765  #485 (line in Coconut source)
    @_coconut_tco  #486 (line in Coconut source)
    def _coconut_lambda_1(n: int):  #486 (line in Coconut source)
        return _coconut_tail_call_of(memo)(  #486 (line in Coconut source)
            ("count", n), (bind)(known(()), (lambda _: known(0) if n == 0 else counting(n - 1) + 1)))  #487 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"int": lambda: int})  #486 (line in Coconut source)



    counting = _coconut_lambda_1  #486 (line in Coconut source)
    assert unIO(runHaxl(env, counting(5000))) == 5000  #489 (line in Coconut source)

    # and many requests, at the same time and one after another
    wide = unIO(runHaxl(env, mapM(ListWombats, list(range(3000)))))  #492 (line in Coconut source)
    assert [len(xs) for xs in wide] == list(range(3000))  #493 (line in Coconut source)
    assert numFetches(unIO(readIORef(env.statsRef))) == 3000  #494 (line in Coconut source)
    @_coconut_tco  #495 (line in Coconut source)
    def _coconut_lambda_2(n: int):  #495 (line in Coconut source)
        if n == 0:  #495 (line in Coconut source)
            return _coconut_tail_call_of(pure)(0)  #495 (line in Coconut source)
        return _coconut_tail_call_of((bind))(ListWombats(n + 5000),  #495 (line in Coconut source)
            (lambda _: chain(n - 1)))  #496 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"int": lambda: int})  #495 (line in Coconut source)



    chain = _coconut_lambda_2  #495 (line in Coconut source)
    assert unIO(runHaxl(env, chain(1000))) == 0  #498 (line in Coconut source)


# WriteTests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep)  #479 (line in Coconut source)


class SimpleWrite(_coconut.NamedTuple("SimpleWrite", [("text", 'str')])):  #504 (line in Coconut source)
    __slots__ = ()  #504 (line in Coconut source)
    _coconut_is_data = True  #504 (line in Coconut source)
    __match_args__ = ('text',)  #504 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #504 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #504 (line in Coconut source)
    def __eq__(self, other):  #504 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #504 (line in Coconut source)
    def __hash__(self):  #504 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #504 (line in Coconut source)
    if not TYPE_CHECKING:  #504 (line in Coconut source)
        text: str  #504 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #504 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #504 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #504 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #504 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #504 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #504 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #504 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #504 (line in Coconut source)


@do  #507 (line in Coconut source)
async def innerWrite() -> GenHaxl[T.Any, T.Any, int]:  #508 (line in Coconut source)
    await tellWrite("inner")  #509 (line in Coconut source)
    return pure(0)  #510 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerWrite)  #507 (line in Coconut source)


@do  #513 (line in Coconut source)
async def outerWrite() -> GenHaxl[T.Any, T.Any, int]:  #514 (line in Coconut source)
    await tellWrite("outer1")  #515 (line in Coconut source)
    inner = await newMemoWith(innerWrite())  #516 (line in Coconut source)
    await runMemo(inner)  #517 (line in Coconut source)
    await runMemo(inner)  #518 (line in Coconut source)
    await tellWrite("outer2")  #519 (line in Coconut source)
    return pure(1)  #520 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerWrite)  #513 (line in Coconut source)


@do  #523 (line in Coconut source)
async def nonMemoWrites() -> GenHaxl[T.Any, T.Any, int]:  #524 (line in Coconut source)
    await tellWrite("inner")  #525 (line in Coconut source)
    await tellWriteNoMemo("inner not memo")  #526 (line in Coconut source)
    return pure(0)  #527 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonMemoWrites)  #523 (line in Coconut source)


def _written(m: T.Any, env: T.Any=None) -> (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[str]]):  #530 (line in Coconut source)
    x, writes = unIO(runHaxlWithWrites((unIO(emptyEnv(())) if env is None else env), m))  #531 (line in Coconut source)
    return (x, flattenWT(writes))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #530 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def _repeated(n: int, m: T.Any) -> T.Any:  #535 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newMemoWith(m),  #535 (line in Coconut source)
        (lambda var: sequence([runMemo(var),] * n)))  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeated)  #535 (line in Coconut source)


def test_writes() -> None:  #540 (line in Coconut source)
    assert _written(sequence([innerWrite(),] * 4)) == ([0,] * 4, ["inner",] * 4)  #541 (line in Coconut source)
    assert _written(_repeated(4, innerWrite())) == ([0,] * 4, ["inner",] * 4)  #542 (line in Coconut source)
    assert _written(  #543 (line in Coconut source)
        (bind)(  #545 (line in Coconut source)
        newMemoWith(innerWrite()),  #544 (line in Coconut source)
        (lambda v: sequence([(seqAr)(innerWrite(), runMemo(v)),] * 4)))) == (  #545 (line in Coconut source)
        [0,] * 4, ["inner",] * 8)  #546 (line in Coconut source)
    assert _written(_repeated(4, outerWrite())) == (  #547 (line in Coconut source)
        [1,] * 4, ["outer1", "inner", "inner", "outer2"] * 4)  #548 (line in Coconut source)
    assert _written(sequence([nonMemoWrites(),] * 4)) == (  #550 (line in Coconut source)
        [0,] * 4, ["inner",] * 4 + ["inner not memo",] * 4)  #551 (line in Coconut source)
    assert _written(_repeated(4, nonMemoWrites())) == (  #553 (line in Coconut source)
        [0,] * 4, ["inner",] * 4 + ["inner not memo",])  #554 (line in Coconut source)

    env = unIO(emptyEnv(()))  #557 (line in Coconut source)
    assert _written(nonMemoWrites(), env)[1] == ["inner", "inner not memo"]  #558 (line in Coconut source)
    assert _written(pure(1), env) == (1, [])  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writes)  #540 (line in Coconut source)


def test_mapWrites() -> None:  #562 (line in Coconut source)
    loud = _coconut_lambda_partial(mapWrites, _coconut_lambda_partial(mapWriteTree, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))))  #563 (line in Coconut source)
    assert _written(loud(nonMemoWrites())) == (0, ["INNER", "INNER NOT MEMO"])  #564 (line in Coconut source)
    assert _written((seqM)(outerWrite(), loud(outerWrite())))[1] == [  #565 (line in Coconut source)
        "outer1", "inner", "inner", "outer2", "OUTER1", "INNER", "INNER", "OUTER2"]  #566 (line in Coconut source)
    memoized = newMemoWith(nonMemoWrites())  #568 (line in Coconut source)
    assert _written((bind)(memoized, (lambda v: (seqM)(loud(runMemo(v)), runMemo(v)))))[1] == [  #569 (line in Coconut source)
        "INNER", "inner", "INNER NOT MEMO"]  #570 (line in Coconut source)
    assert _written((bind)(memoized, (lambda v: (seqM)(runMemo(v), loud(runMemo(v))))))[1] == [  #572 (line in Coconut source)
        "inner", "INNER", "inner not memo"]  #573 (line in Coconut source)
    assert _written(loud(pure(0))) == (0, [])  #575 (line in Coconut source)
    result, writes = _written(  #576 (line in Coconut source)
        loud(try_((seqM)(nonMemoWrites(), throw(NotFound("exception"))))))  #577 (line in Coconut source)
    assert (result, writes) == (Left(NotFound("exception")), ["INNER", "INNER NOT MEMO"])  #579 (line in Coconut source)
    expected = ["INNER", "INNER NOT MEMO"]  #580 (line in Coconut source)
    assert _written(loud((seqM)(nonMemoWrites(), CountAardvarks("aa"))), exampleEnv()) == (  #581 (line in Coconut source)
        2, expected)  #582 (line in Coconut source)
    assert _written(  #584 (line in Coconut source)
        loud((bind)(CountAardvarks("aa"), (lambda n: fmap(const(n), nonMemoWrites())))),  #585 (line in Coconut source)
        exampleEnv()  #586 (line in Coconut source)
        ) == (2, expected)  #587 (line in Coconut source)


# ParallelTests, and ways of fetching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapWrites)  #562 (line in Coconut source)


class Sleep(_coconut.NamedTuple("Sleep", [("ms", 'int')]), ConcurrentIO[int]):  #593 (line in Coconut source)
    __slots__ = ()  #593 (line in Coconut source)
    _coconut_is_data = True  #593 (line in Coconut source)
    __match_args__ = ('ms',)  #593 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #593 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #593 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #593 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #593 (line in Coconut source)
    def __eq__(self, other):  #593 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #593 (line in Coconut source)
    def __hash__(self):  #593 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #593 (line in Coconut source)
    if not TYPE_CHECKING:  #593 (line in Coconut source)
        ms: int  #593 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #593 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #593 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #593 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #593 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #593 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ms,) = _coconut.data_field_getters(1)  #593 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #593 (line in Coconut source)

    @_coconut_tco  #594 (line in Coconut source)
    def __performIO__(self) -> IO[int]:  #594 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(threadDelay(self.ms * 1000), pure(self.ms))  #594 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ms',))  #594 (line in Coconut source)

@_coconut_tco  #597 (line in Coconut source)
def _sleepEnv() -> Env[T.Any, T.Any]:  #597 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #597 (line in Coconut source)
        (bind)  #599 (line in Coconut source)
        (  #597 (line in Coconut source)
        mkConcurrentIOState,  #598 (line in Coconut source)
        (lambda state: initEnv(stateSet(ConcurrentIO, state, stateEmpty), ()))))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sleepEnv)  #597 (line in Coconut source)


def test_concurrent() -> None:  #603 (line in Coconut source)
    sleepReturn = lambda x, ms: fmap(const(x), Sleep(ms))  #604 (line in Coconut source)
    start = time.monotonic()  #605 (line in Coconut source)
    assert unIO(runHaxl(_sleepEnv(), Sleep(150) + Sleep(200) + Sleep(100))) == 450  #606 (line in Coconut source)
    assert time.monotonic() - start < 0.4  #607 (line in Coconut source)
    assert unIO(runHaxl(  #608 (line in Coconut source)
        _sleepEnv(),  #609 (line in Coconut source)
        (pOr)((pOr)(sleepReturn(False, 5), sleepReturn(False, 10)), sleepReturn(False, 20))  #610 (line in Coconut source)
        )) is False  #611 (line in Coconut source)
    assert unIO(runHaxl(_sleepEnv(), sequence([  #612 (line in Coconut source)
        (pOr)(sleepReturn(False, 10), sleepReturn(False, 11)),  #613 (line in Coconut source)
        (pOr)(sleepReturn(False, 12), sleepReturn(True, 13)),  #614 (line in Coconut source)
        (pOr)(sleepReturn(True, 14), sleepReturn(False, 15)),  #615 (line in Coconut source)
        (pOr)(sleepReturn(True, 16), sleepReturn(True, 17))  #616 (line in Coconut source)
        ]))) == [False, True, True, True]  #617 (line in Coconut source)
    # the first True is enough
    began = time.monotonic()  #619 (line in Coconut source)
    assert (  #620 (line in Coconut source)
        unIO(runHaxl(_sleepEnv(), (pOr)(sleepReturn(True, 3000), sleepReturn(True, 20))))  #621 (line in Coconut source)
        is True)  #622 (line in Coconut source)
    assert time.monotonic() - began < 2  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_concurrent)  #603 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #627 (line in Coconut source)
class Work(DataSource[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #627 (line in Coconut source)
    """Things to work out, whose state is a way of fetching them, given a function."""  #628 (line in Coconut source)

    @staticmethod  #630 (line in Coconut source)
    def __fetch__(state: T.Any, flags: Flags, user: T.Any) -> PerformFetch:  #631 (line in Coconut source)
        return state  #631 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #631 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #631 (line in Coconut source)

class SumTo(_coconut.NamedTuple("SumTo", [("n", 'int')]), Work[int]):  #634 (line in Coconut source)
    __slots__ = ()  #634 (line in Coconut source)
    _coconut_is_data = True  #634 (line in Coconut source)
    __match_args__ = ('n',)  #634 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #634 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #634 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #634 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #634 (line in Coconut source)
    def __eq__(self, other):  #634 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #634 (line in Coconut source)
    def __hash__(self):  #634 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #634 (line in Coconut source)
    if not TYPE_CHECKING:  #634 (line in Coconut source)
        n: int  #634 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #634 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #634 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #634 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #634 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #634 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #634 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #634 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #634 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def _answer(req: T.Any) -> IO[int]:  #637 (line in Coconut source)
    if req.n < 0:  #638 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(NotFound(show(req)))  #639 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: sum(range(req.n + 1)))  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #637 (line in Coconut source)


@do  #643 (line in Coconut source)
async def _enqueue(jobs: MVar[T.Any], req: T.Any) -> IO[T.Any]:  #644 (line in Coconut source)
    var = await newEmptyMVar  #645 (line in Coconut source)
    await modifyMVar_(  #646 (line in Coconut source)
        jobs, lambda js: pure([*js, (bind)(tryWithRethrow(_answer(req)), _coconut_partial(putMVar, var))]))  #647 (line in Coconut source)
    return pure(takeMVar(var))  #649 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enqueue)  #643 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def _process(jobs: MVar[T.Any]) -> IO[T.Any]:  #652 (line in Coconut source)
    return _coconut_tail_call_of((bind))(swapMVar(jobs, []), _coconut_partial(mapM_, ident))  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_process)  #652 (line in Coconut source)


_nothing: IO[T.Any] = (asTypeOf)(pure(()), _answer(SumTo(1)))  #655 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #655 (line in Coconut source)
@_coconut_tco  #656 (line in Coconut source)
def _coconut_lambda_3(use: T.Any):  #656 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newMVar([]), use)  #656 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3)  #656 (line in Coconut source)



_withJobs = _coconut_lambda_3  #656 (line in Coconut source)


def test_ways_of_fetching() -> None:  #659 (line in Coconut source)
    ways: _coconut.typing.Sequence[PerformFetch] = [  #660 (line in Coconut source)
        syncFetch(_withJobs, _process, _enqueue),  #661 (line in Coconut source)
        asyncFetch(_withJobs, _process, _enqueue),  #662 (line in Coconut source)
        asyncFetchWithDispatch(_withJobs, _process, const(_nothing), _enqueue),  #663 (line in Coconut source)
        asyncFetchAcquireRelease(  #664 (line in Coconut source)
            newMVar([]), const(_nothing), _process, const(_nothing), _enqueue),  #665 (line in Coconut source)
        backgroundFetchSeq(_coconut_forward_compose(_answer, tryWithRethrow)),  #667 (line in Coconut source)
        backgroundFetchPar(_coconut_forward_compose(_answer, tryWithRethrow)),  #668 (line in Coconut source)
        backgroundFetchAcquireReleaseMVar(  #669 (line in Coconut source)
            newMVar([]),  #670 (line in Coconut source)
            const(_nothing),  #671 (line in Coconut source)
            lambda _, var: void(tryPutMVar(var, ())),  #672 (line in Coconut source)
            _process,  #673 (line in Coconut source)
            _enqueue)]  #674 (line in Coconut source)
    envs = [unIO(initEnv(stateSet(Work, way, stateEmpty), ())) for way in ways]  #677 (line in Coconut source)
    m = (pair)(mapM(SumTo, [1, 10, 100]), try_(SumTo(-1)))  #678 (line in Coconut source)
    expected = ([1, 55, 5050], Left(NotFound("SumTo (-1)")))  #679 (line in Coconut source)
    assert [unIO(runHaxl(env, m)) for env in envs] == [expected,] * len(ways)  #680 (line in Coconut source)
    assert (  #681 (line in Coconut source)
        [unIO(runHaxl(_reporting(env), fmap(sum, mapM(SumTo, [3, 4])))) for env in envs]  #682 (line in Coconut source)
        == [16,] * len(ways))  #683 (line in Coconut source)
    assert [_fetches(env) for env in envs] == [2,] * len(ways)  #685 (line in Coconut source)

    stub = unIO(initEnv(stateSet(Work, stubFetch(_coconut_forward_compose(show, FetchError)), stateEmpty), ()))  #687 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(stub, SumTo(3)))) == FetchError("SumTo 3")  #688 (line in Coconut source)
    missing = unIO(emptyEnv(()))  #689 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(missing, SumTo(3)))) == DataSourceError(  #690 (line in Coconut source)
        "data source not initialized: Work: SumTo 3")  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ways_of_fetching)  #659 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #695 (line in Coconut source)
class Forgetful(DataSource[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #695 (line in Coconut source)
    """A data source that never answers."""  #696 (line in Coconut source)

    @staticmethod  #698 (line in Coconut source)
    @_coconut_tco  #699 (line in Coconut source)
    def __fetch__(state: T.Any, flags: Flags, user: T.Any) -> PerformFetch:  #699 (line in Coconut source)
        return _coconut_tail_call_of(SyncFetch)(const(_nothing))  #700 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #700 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #700 (line in Coconut source)

class Anything(_coconut.collections.namedtuple("Anything", ()), Forgetful[int]):  #703 (line in Coconut source)
    __slots__ = ()  #703 (line in Coconut source)
    _coconut_is_data = True  #703 (line in Coconut source)
    __match_args__ = ()  #703 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #703 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #703 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #703 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #703 (line in Coconut source)
    def __eq__(self, other):  #703 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #703 (line in Coconut source)
    def __hash__(self):  #703 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #703 (line in Coconut source)
    if not TYPE_CHECKING:  #703 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #703 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #703 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #703 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #703 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #703 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #703 (line in Coconut source)



def test_no_answer() -> None:  #706 (line in Coconut source)
    env = unIO(initEnv(stateSet(Forgetful, (), stateEmpty), ()))  #707 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runHaxl(env, Anything()))), LogicBug)  #708 (line in Coconut source)


# Flags, profiles, and exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_answer)  #706 (line in Coconut source)


def test_flags() -> None:  #714 (line in Coconut source)
    assert show(defaultReportFlags) == "00000"  #715 (line in Coconut source)
    assert show(profilingReportFlags) == "00111"  #716 (line in Coconut source)
    labels = setReportFlag(ReportExceptionLabelStack(), defaultReportFlags)  #717 (line in Coconut source)
    assert reports(ReportProfiling(), labels)  #718 (line in Coconut source)
    assert not reports(  #719 (line in Coconut source)
        ReportExceptionLabelStack(), clearReportFlag(ReportProfiling(), labels))  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_flags)  #714 (line in Coconut source)


def test_profile() -> None:  #724 (line in Coconut source)
    env = exampleEnv()  #725 (line in Coconut source)
    flags = env.flags._replace(report=reduce(  #726 (line in Coconut source)
        flip(setReportFlag),  #727 (line in Coconut source)
        [ReportFetchStats(), ReportFetchStack(), ReportExceptionLabelStack()],  #728 (line in Coconut source)
        defaultReportFlags))  #729 (line in Coconut source)
    profiled = env.with_(flags=flags)  #731 (line in Coconut source)
    m = withLabel(  #732 (line in Coconut source)
        "outer",  #733 (line in Coconut source)
        withLabel("inner", CountAardvarks("a")) + memo("w", _wombats()) + memo(  #734 (line in Coconut source)
            "w", _wombats()))  #735 (line in Coconut source)
    assert unIO(runHaxl(profiled, m)) == 61  #738 (line in Coconut source)
    p = unIO(readIORef(env.profRef))  #739 (line in Coconut source)
    assert p.profileTree == {("MAIN", 0): 0, ("outer", 0): 1, ("inner", 1): 2}  #740 (line in Coconut source)
    assert {key: d.profileLabelHits for key, d in p.profile.items()} == {  #741 (line in Coconut source)
        0: 0, 1: 1, 2: 1}  #742 (line in Coconut source)
    assert len(p.profile[2].profileFetches) == 1  #744 (line in Coconut source)
    assert [m.profileMemoWasCached for m in p.profile[1].profileMemos] == [True, False]  #745 (line in Coconut source)
    calls = [  #746 (line in Coconut source)
        s for s in unIO(readIORef(env.statsRef)).fetches if (isinstance)(s, FetchCall)]  #747 (line in Coconut source)
    assert ['CountAardvarks "a"', ["inner", "outer", "MAIN"]] in [  #749 (line in Coconut source)
        [c.fetchReq, list(c.fetchStack)] for c in calls]  #750 (line in Coconut source)

    exc = raised(  #753 (line in Coconut source)
        lambda: unIO(  #754 (line in Coconut source)
            runHaxl(profiled, withLabel("a", withLabel("b", throw(NotFound("x")))))))  #755 (line in Coconut source)
    assert str(exc) == "x\n  MAIN\n  a\n  b"  #758 (line in Coconut source)
    assert decode(dict[str, T.Any], encode(exc)) == Just({  #759 (line in Coconut source)
        "stack": ["MAIN", "a", "b"],  #760 (line in Coconut source)
        "type": "LogicError",  #761 (line in Coconut source)
        "name": "NotFound",  #762 (line in Coconut source)
        "txt": 'NotFound "x"'})  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_profile)  #724 (line in Coconut source)


def test_exception_kinds() -> None:  #767 (line in Coconut source)
    run = lambda m: unIO(runHaxl(exampleEnv(), m))  #768 (line in Coconut source)
    assert run(catchAny(throw(NotFound("x")), pure(1))) == 1  #769 (line in Coconut source)
    assert run(catchAny(throw(FetchError("x")), pure(1))) == 1  #770 (line in Coconut source)
    assert (  #771 (line in Coconut source)
        raised(lambda: run(catchAny(throw(CriticalError("x")), pure(1))))  #772 (line in Coconut source)
        == CriticalError("x"))  #773 (line in Coconut source)
    @_coconut_tco  #775 (line in Coconut source)
    def _coconut_lambda_4(e: LogicError):  #776 (line in Coconut source)
        return _coconut_tail_call_of(pure)(show(e))  #776 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #775 (line in Coconut source)
        lambda: {"LogicError": lambda: LogicError})  #776 (line in Coconut source)



    assert (  #775 (line in Coconut source)
        run((catch)(throw(EmptyList("x")), (_coconut_lambda_4)))  #776 (line in Coconut source)
        == 'EmptyList "x"')  #777 (line in Coconut source)
    assert raised(lambda: run((bind)(fail("no"), CountAardvarks))) == MonadFail("no")  #779 (line in Coconut source)

    # exceptions of IO can only be caught if they're made into ones that can
    broken = (bind)(GenHaxl(const(Done(1))), (lambda x: pure(x // 0)))  #782 (line in Coconut source)
    assert (  #783 (line in Coconut source)
        (isinstance)(  #785 (line in Coconut source)
        raised(lambda: run(try_((bind)(CountAardvarks("a"), const(broken))))),  #784 (line in Coconut source)
        ZeroDivisionError))  #785 (line in Coconut source)
    assert (  #787 (line in Coconut source)
        (isLeft)(  #789 (line in Coconut source)
        run(try_(unsafeToHaxlException((bind)(CountAardvarks("a"), const(broken)))))))  #788 (line in Coconut source)
    assert run(tryToHaxlException((bind)(CountAardvarks("a"), const(broken)))) == Left(  #791 (line in Coconut source)
        NonHaxlException(repr(raised(lambda: 1 // 0))))  #792 (line in Coconut source)
    assert run(tryToHaxlException(CountAardvarks("a"))) == Right(1)  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exception_kinds)  #767 (line in Coconut source)


def test_fallback_and_uncached() -> None:  #797 (line in Coconut source)
    env = exampleEnv()  #798 (line in Coconut source)
    fallback = DataCacheLookup(  #799 (line in Coconut source)
        lambda req: IO(  #800 (line in Coconut source)
            lambda: Just(Ok(100, Nothing())) if req == CountAardvarks(  #801 (line in Coconut source)
                "known"  #802 (line in Coconut source)
            ) else Nothing()))  #803 (line in Coconut source)
    other = env.with_(dataCacheFetchFallback=Just(fallback))  #806 (line in Coconut source)
    assert unIO(runHaxl(other, CountAardvarks("known") + CountAardvarks("aa"))) == 102  #807 (line in Coconut source)
    assert (  #808 (line in Coconut source)
        unIO(  #809 (line in Coconut source)
            runHaxl(  #810 (line in Coconut source)
                env,  #811 (line in Coconut source)
                uncachedRequest(CountAardvarks("b")) + uncachedRequest(  #812 (line in Coconut source)
                    CountAardvarks("b"))))  #813 (line in Coconut source)
        == 0)  #817 (line in Coconut source)
    assert _fetches(env) == 4  #819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fallback_and_uncached)  #797 (line in Coconut source)


def test_withEnv() -> None:  #822 (line in Coconut source)
    env1 = taoEnv(False)  #823 (line in Coconut source)
    other = env1.with_(userEnv={"A": 4})  #824 (line in Coconut source)
    assert (  #825 (line in Coconut source)
        unIO(runHaxl(env1, (pair)(friendCount(id1), withEnv(other, friendCount(id1)))))  #826 (line in Coconut source)
        == (6, 5))  #827 (line in Coconut source)
    assert unIO((bind)(sanitizeEnv(env1), _coconut_complex_partial(runHaxl, {1: friendCount(id1)}, 2, ()))) == 6  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_withEnv)  #822 (line in Coconut source)


def test_applicative_functions() -> None:  #832 (line in Coconut source)
    run = lambda m: unIO(runHaxl(exampleEnv(), m))  #833 (line in Coconut source)
    assert run(filterM(lambda n: fmap((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), (fmap)(len, ListWombats(n))), [1, 2, 3])) == [  #834 (line in Coconut source)
        2, 3]  #835 (line in Coconut source)
    assert run(forM_([1, 2], ListWombats)) == ()  #837 (line in Coconut source)
    assert run(sequence_([ListWombats(1),])) == ()  #838 (line in Coconut source)
    assert run(andThen(ListWombats(1), CountAardvarks("a"))) == 1  #839 (line in Coconut source)
    assert run(2 * CountAardvarks("aa") - 1) == 3  #840 (line in Coconut source)
    assert run(-CountAardvarks("aa") / 4) == -0.5  #841 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicative_functions)  #832 (line in Coconut source)
