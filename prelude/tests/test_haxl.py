#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdbf1e79d

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_haxl.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Haxl, most of which are the haxl package's own."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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


import time  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #8 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #8 (line in Coconut source)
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
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Haxl.Core")  # NOQA (all of it is tested)  #18 (line in Coconut source)
from prelude.Haxl.Core import *  # NOQA (all of it is tested)  #18 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #18 (line in Coconut source)
from prelude.Haxl.Core import testReportFlag as reports  #19 (line in Coconut source)
from prelude.Haxl.Core.Monad import Done  #20 (line in Coconut source)
from prelude.Haxl.Core.Parallel import biselect  #21 (line in Coconut source)
from prelude.Haxl.DataSource.ConcurrentIO import ConcurrentIO  #22 (line in Coconut source)
from prelude.Haxl.DataSource.ConcurrentIO import ConcurrentIOState  #22 (line in Coconut source)
from prelude.Haxl.DataSource.ConcurrentIO import mkConcurrentIOState  #22 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Haxl.Prelude")  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Haxl.Prelude import *  # NOQA (all of it is tested)  #25 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #25 (line in Coconut source)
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
        __reduce_ex__ = _coconut.object.__reduce_ex__  #56 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #56 (line in Coconut source)
        __iter_getitem__ = None  #56 (line in Coconut source)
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
        __reduce_ex__ = _coconut.object.__reduce_ex__  #57 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #57 (line in Coconut source)
        __iter_getitem__ = None  #57 (line in Coconut source)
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
                if _coconut.isinstance(_coconut_match_temp_0, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch)):  #63 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #63 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, CountAardvarks if TYPE_CHECKING or _coconut_type(CountAardvarks) is _coconut_type else _coconut_checkable(CountAardvarks)):  #63 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, CountAardvarks, 'CountAardvarks', 1)  #63 (line in Coconut source)
                            if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == "BANG"):  #63 (line in Coconut source)
                                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                    _coconut_match_check_0 = True  #63 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #63 (line in Coconut source)
                        _coconut_match_check_0 = None  #63 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, BlockedFetch, 'BlockedFetch', 2, ())  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(ValueError("BANG"))  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if not TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch))) if _coconut_match_args_len == 1 else False  #64 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #64 (line in Coconut source)
                if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch)):  #64 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #64 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #64 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_5[1]  #64 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, CountAardvarks if TYPE_CHECKING or _coconut_type(CountAardvarks) is _coconut_type else _coconut_checkable(CountAardvarks)):  #64 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, CountAardvarks, 'CountAardvarks', 1)  #64 (line in Coconut source)
                                if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[0] == "BANG2"):  #64 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                        _coconut_match_check_0 = True  #64 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #64 (line in Coconut source)
                            _coconut_match_check_0 = None  #64 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, BlockedFetch, 'BlockedFetch', 2, ())  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    var = _coconut_match_set_name_var  #64 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(putSuccess(var, 1), const(throwIO(ValueError("BANG2"))))  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #66 (line in Coconut source)
                if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch)):  #66 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #66 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #66 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, CountAardvarks if TYPE_CHECKING or _coconut_type(CountAardvarks) is _coconut_type else _coconut_checkable(CountAardvarks)):  #66 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, CountAardvarks, 'CountAardvarks', 1)  #66 (line in Coconut source)
                                if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_11[0] == "BANG3"):  #66 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                        _coconut_match_check_0 = True  #66 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #66 (line in Coconut source)
                            _coconut_match_check_0 = None  #66 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, BlockedFetch, 'BlockedFetch', 2, ())  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)

                    return _coconut_tail_call_of(throwIO)(ThreadKilled())  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #67 (line in Coconut source)
                if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #67 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch)):  #67 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #67 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13[0]  #67 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_13[1]  #67 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_14, CountAardvarks if TYPE_CHECKING or _coconut_type(CountAardvarks) is _coconut_type else _coconut_checkable(CountAardvarks)):  #67 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, CountAardvarks, 'CountAardvarks', 1)  #67 (line in Coconut source)
                                if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_15[0] == "BANG4"):  #67 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                        _coconut_match_check_0 = True  #67 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #67 (line in Coconut source)
                            _coconut_match_check_0 = None  #67 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, BlockedFetch, 'BlockedFetch', 2, ())  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    var = _coconut_match_set_name_var  #67 (line in Coconut source)

                    return _coconut_tail_call_of(putFailure)(var, NotFound("BANG4"))  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #68 (line in Coconut source)
                if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #68 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch)):  #68 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #68 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_17[0]  #68 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_17[1]  #68 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_18, CountAardvarks if TYPE_CHECKING or _coconut_type(CountAardvarks) is _coconut_type else _coconut_checkable(CountAardvarks)):  #68 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, CountAardvarks, 'CountAardvarks', 1)  #68 (line in Coconut source)
                                if _coconut_match_temp_19 is not None:  #68 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_19[0]  #68 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                        _coconut_match_check_0 = True  #68 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #68 (line in Coconut source)
                            _coconut_match_check_0 = None  #68 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, BlockedFetch, 'BlockedFetch', 2, ())  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    text = _coconut_match_set_name_text  #68 (line in Coconut source)
                    var = _coconut_match_set_name_var  #68 (line in Coconut source)

                    return _coconut_tail_call_of(putSuccess)(var, text.count("a"))  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #69 (line in Coconut source)
                if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #69 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, BlockedFetch if TYPE_CHECKING or _coconut_type(BlockedFetch) is _coconut_type else _coconut_checkable(BlockedFetch)):  #69 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, BlockedFetch, 'BlockedFetch', 2)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #69 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21[0]  #69 (line in Coconut source)
                            _coconut_match_set_name_var = _coconut_match_temp_21[1]  #69 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_22, ListWombats if TYPE_CHECKING or _coconut_type(ListWombats) is _coconut_type else _coconut_checkable(ListWombats)):  #69 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, ListWombats, 'ListWombats', 1)  #69 (line in Coconut source)
                                if _coconut_match_temp_23 is not None:  #69 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_23[0]  #69 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                        _coconut_match_check_0 = True  #69 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #69 (line in Coconut source)
                            _coconut_match_check_0 = None  #69 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_20, BlockedFetch, 'BlockedFetch', 2, ())  #69 (line in Coconut source)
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



        if not _coconut_match_check_0:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fetch1', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #60 (line in Coconut source)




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
        __reduce_ex__ = _coconut.object.__reduce_ex__  #100 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #100 (line in Coconut source)
        __iter_getitem__ = None  #100 (line in Coconut source)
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
@_coconut_lazy_annotated  #135 (line in Coconut source)
async def batching1() -> GenHaxl[T.Any, T.Any, int]:  #135 (line in Coconut source)
    a = await id1  #136 (line in Coconut source)
    b = await id2  #137 (line in Coconut source)
    return fmap(len, liftA2((_coconut.operator.add), FriendsOf(a), FriendsOf(b)))  #138 (line in Coconut source)



@do  #141 (line in Coconut source)
@_coconut_lazy_annotated  #142 (line in Coconut source)
async def batching2() -> GenHaxl[T.Any, T.Any, int]:  #142 (line in Coconut source)
    a = await id1  #143 (line in Coconut source)
    b = await id2  #144 (line in Coconut source)
    fs = await mapM(FriendsOf, [a, b])  #145 (line in Coconut source)
    return (  #146 (line in Coconut source)
        (pure)(  #150 (line in Coconut source)
        (sum)(  #149 (line in Coconut source)
        (map)(len, fs))))  #148 (line in Coconut source)



batching3 = fmap(len, (_coconut_op_U2e_U2b_U2b)(((bind)(id1, FriendsOf)), ((bind)(id2, FriendsOf))))  #154 (line in Coconut source)
batching4 = friendCount(id1) + friendCount(id2)  #155 (line in Coconut source)
batching5 = ifThenElse((_coconut_op_U2e_U3e)(friendCount(id1), friendCount(id2)), pure(1), pure(2))  #156 (line in Coconut source)
batching7 = ifThenElse((_coconut_op_U2e_U3e)(  #157 (line in Coconut source)
    friendCount(id1), 0), friendCount(id1) + friendCount(id2), pure(0))  #158 (line in Coconut source)
batching8 = ifThenElse(  #160 (line in Coconut source)
    (_coconut_op_U2e_U7c_U7c)(((_coconut_op_U2e_U3d_U3d)(friendCount(id3), 0)), ((_coconut_op_U2e_U26_U26)(((_coconut_op_U2e_U3e)(friendCount(id1), 0)), ((_coconut_op_U2e_U3e)(friendCount(id2), 0))))),  #161 (line in Coconut source)
    friendCount(id1) + friendCount(id2),  #162 (line in Coconut source)
    pure(0))  #163 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _fetches(env: Env[T.Any, T.Any]) -> int:  #167 (line in Coconut source)
    return _coconut_tail_call_of(numFetches)(unIO(readIORef(env.statsRef)))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fetches)  #167 (line in Coconut source)


@pytest.mark.parametrize("future", [False, True])  #170 (line in Coconut source)
@_coconut_lazy_annotated  #171 (line in Coconut source)
def test_batching(future) -> None:  #171 (line in Coconut source)
    batchings = [  #172 (line in Coconut source)
        batching1(), batching2(), batching3, batching4, batching5,  #173 (line in Coconut source)
        sequence([batching1(), batching2(), batching3, batching4, batching5]),  #174 (line in Coconut source)
        batching7, batching8,  #175 (line in Coconut source)
        (seqM)(((bind)(id1, FriendsOf)), friendCount(id2))]  #176 (line in Coconut source)
    envs = [taoEnv(future) for _ in batchings]  #178 (line in Coconut source)
    assert [unIO(runHaxl(env, b)) for env, b in zip(envs, batchings)] == [  #179 (line in Coconut source)
        12, 12, 12, 12, 2, [12, 12, 12, 12, 2], 12, 12, 6]  #180 (line in Coconut source)
    # (that is what needs one after another: 8 looks at friends of C before anything else)
    if not future:  #183 (line in Coconut source)
        assert [  #184 (line in Coconut source)
            len([  #185 (line in Coconut source)
                    s  #187 (line in Coconut source)
                    for s in unIO(readIORef(env.statsRef)).fetches  #188 (line in Coconut source)
                    if (isinstance)(s, FetchBatch)])  #189 (line in Coconut source)
            for env in envs  #192 (line in Coconut source)
            ] == [1, 1, 1, 1, 1, 1, 2, 3, 2]  #193 (line in Coconut source)



@pytest.mark.parametrize("future", [False, True])  #196 (line in Coconut source)
@_coconut_lazy_annotated  #197 (line in Coconut source)
def test_caching(future) -> None:  #197 (line in Coconut source)
    nf = friendCount  #198 (line in Coconut source)
    cases = [  #199 (line in Coconut source)
        nf(id1) + nf(id2) + nf(id3) + nf(id3),  #200 (line in Coconut source)
        ifThenElse((_coconut_op_U2e_U3e)(nf(id1), 0), nf(id2) + nf(id3), pure(0)),  #201 (line in Coconut source)
        ifThenElse((_coconut_op_U2e_U3e)(nf(id1), 0), nf(id1) + nf(id2) + nf(id3), pure(0))]  #202 (line in Coconut source)
    envs = [taoEnv(future) for _ in cases]  #204 (line in Coconut source)
    assert [unIO(runHaxl(env, m)) for env, m in zip(envs, cases)] == [24, 12, 18]  #205 (line in Coconut source)
    assert [_fetches(env) for env in envs] == [3, 3, 3]  #206 (line in Coconut source)

    # the caches can be used again, for another environment, even without a data source
    old = envs[0]  #209 (line in Coconut source)
    new = unIO(initEnvWithData(stateEmpty, old.userEnv, caches(old)))  #210 (line in Coconut source)
    assert unIO(readIORef(new.callIdRef)) > 0  #211 (line in Coconut source)
    assert unIO(runHaxl(new, batching7)) == 12  #212 (line in Coconut source)

    # and without caching, things are fetched again
    forgetful = taoEnv(future)  #215 (line in Coconut source)
    assert unIO(runHaxl(  #216 (line in Coconut source)
        forgetful.with_(flags=forgetful.flags._replace(caching=0)), cases[2]  #217 (line in Coconut source)
        )) == 18  #218 (line in Coconut source)
    assert _fetches(forgetful) == 4  #219 (line in Coconut source)



@pytest.mark.parametrize("future", [False, True])  #222 (line in Coconut source)
@_coconut_lazy_annotated  #223 (line in Coconut source)
def test_exceptions(future) -> None:  #223 (line in Coconut source)
    run = lambda m: unIO(runHaxl(taoEnv(future), m))  #224 (line in Coconut source)
    assert run(withDefault([], FriendsOf(101))) == []  #225 (line in Coconut source)
    assert run(  #226 (line in Coconut source)
        liftA2((_coconut.operator.add), withDefault([], FriendsOf(101)), withDefault([], FriendsOf(2)))  #227 (line in Coconut source)
        ) == [7, 8, 9, 10, 11, 12]  #228 (line in Coconut source)
    assert raised(lambda: run(FriendsOf(101))) == NotFound("FriendsOf 101")  #229 (line in Coconut source)

    # which exception comes out doesn't depend on what has been fetched already
    m = try_(sequence([  #232 (line in Coconut source)
        (bind)(((bind)(id1, FriendsOf)), const(throw(NotFound("xxx")))),  #233 (line in Coconut source)
        throw(NotFound("yyy"))])  #234 (line in Coconut source)
        , NotFound)  #235 (line in Coconut source)
    env = taoEnv(future)  #236 (line in Coconut source)
    assert unIO(runHaxl(env, m)) == Left(NotFound("xxx"))  #237 (line in Coconut source)
    assert unIO(runHaxl(env, m)) == Left(NotFound("xxx"))  #238 (line in Coconut source)



@pytest.mark.parametrize("future", [False, True])  #241 (line in Coconut source)
@_coconut_lazy_annotated  #242 (line in Coconut source)
def test_pOr_pAnd(future) -> None:  #242 (line in Coconut source)
    env = taoEnv(future)  #243 (line in Coconut source)
    run = lambda m: unIO(runHaxl(env, m))  #244 (line in Coconut source)
    bools = [False, True]  #245 (line in Coconut source)
    pairs = [(x, y) for x in bools for y in bools]  #246 (line in Coconut source)
    assert [run((pOr)(pure(x), pure(y))) for x, y in pairs] == [False, True, True, True]  #247 (line in Coconut source)
    assert [run((pAnd)(pure(x), pure(y))) for x, y in pairs] == [False, False, False, True]  #248 (line in Coconut source)

    foo = NotFound("foo")  #250 (line in Coconut source)
    cases = [(pOr, True), (pAnd, False)]  #251 (line in Coconut source)
    assert [run(try_((op)(pure(x), throw(foo)))) for op, x in cases] == [  #252 (line in Coconut source)
        Right(True), Right(False)]  #253 (line in Coconut source)
    assert [run(try_((op)(throw(foo), pure(x)))) for op, x in cases] == [Left(foo),] * 2  #255 (line in Coconut source)

    # if one of them has to wait, the other can be what decides
    late = lambda n: (bind)(FriendsOf(n), const(throw(foo)))  #258 (line in Coconut source)
    assert [run(try_((op)(late(1), pure(x)))) for op, x in cases] == [  #259 (line in Coconut source)
        Right(True), Right(False)]  #260 (line in Coconut source)
    run(FriendsOf(1))  #262 (line in Coconut source)
    assert [run(try_((op)(late(1), pure(x)))) for op, x in cases] == [Left(foo),] * 2  #263 (line in Coconut source)
    assert [run(try_((op)(late(2), pure(not x)))) for op, x in cases] == [Left(foo),] * 2  #264 (line in Coconut source)

    assert (  #266 (line in Coconut source)
        run(biselect(pure(Right(1)), (bind)(FriendsOf(3), (lambda xs: pure(Right(len(xs)))))))  #267 (line in Coconut source)
        == Right((1, 6)))  #268 (line in Coconut source)
    assert (  #270 (line in Coconut source)
        run(biselect((bind)(FriendsOf(4), const(pure(Right(1)))), pure(Left("no"))))  #271 (line in Coconut source)
        == Left("no"))  #272 (line in Coconut source)
    assert (isinstance)(run(unsafeChooseFirst(FriendsOf(4), pure(3))), (Left, Right))  #274 (line in Coconut source)
    assert run(unsafeChooseFirst(pure(2), pure(3))) == Left(2)  #275 (line in Coconut source)


# TestExampleDataSource:



def test_example() -> None:  #281 (line in Coconut source)
    env = exampleEnv()  #282 (line in Coconut source)
    assert unIO(runHaxl(env, CountAardvarks("abcabc") + fmap(len, ListWombats(3)))) == 5  #283 (line in Coconut source)
    (stats,) = unIO(readIORef(env.statsRef)).fetches  #284 (line in Coconut source)
    assert (isinstance)(stats, FetchBatch)  #285 (line in Coconut source)
    assert (stats.fetchDataSource, stats.fetchBatchSize) == ("ExampleDataSource", 2)  #286 (line in Coconut source)
    assert len(stats.fetchIds) == 2  #287 (line in Coconut source)
    assert ppStats(unIO(readIORef(env.statsRef))).startswith("[")  #288 (line in Coconut source)
    assert "1 - ExampleDataSource: 2 fetches (" in ppStats(unIO(readIORef(env.statsRef)))  #289 (line in Coconut source)
    assert '"datasource":"ExampleDataSource"' in str(encode(stats))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_example)  #281 (line in Coconut source)


def test_order() -> None:  #293 (line in Coconut source)
    env = exampleEnv()  #294 (line in Coconut source)
    ref = unIO(newIORef([]))  #295 (line in Coconut source)
    tick = lambda n: unsafeLiftIO(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [n,]}, 2, ()))))  #296 (line in Coconut source)

    @do  #298 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"GenHaxl": lambda: not TYPE_CHECKING and GenHaxl, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #299 (line in Coconut source)
    async def left() -> GenHaxl[T.Any, T.Any, int]:  #299 (line in Coconut source)
        await tick(1)  #300 (line in Coconut source)
        r = await CountAardvarks("abcabc")  #301 (line in Coconut source)
        await tick(2)  #302 (line in Coconut source)
        return pure(r)  #303 (line in Coconut source)


    @do  #305 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"GenHaxl": lambda: not TYPE_CHECKING and GenHaxl, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #306 (line in Coconut source)
    async def right() -> GenHaxl[T.Any, T.Any, int]:  #306 (line in Coconut source)
        await tick(3)  #307 (line in Coconut source)
        r = await ListWombats(3)  #308 (line in Coconut source)
        await tick(4)  #309 (line in Coconut source)
        return pure(len(r))  #310 (line in Coconut source)


    assert unIO(runHaxl(env, left() + right())) == 5  #312 (line in Coconut source)
    assert unIO(readIORef(ref)) == [1, 3, 2, 4]  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_order)  #293 (line in Coconut source)


def test_cacheRequest() -> None:  #316 (line in Coconut source)
    env = exampleEnv()  #317 (line in Coconut source)

    @do  #319 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"GenHaxl": lambda: not TYPE_CHECKING and GenHaxl, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #320 (line in Coconut source)
    async def known() -> GenHaxl[T.Any, T.Any, int]:  #320 (line in Coconut source)
        await cacheRequest(CountAardvarks("xxx"), Right(3))  #321 (line in Coconut source)
        await cacheRequest(ListWombats(1000000), Right([1, 2, 3]))  #322 (line in Coconut source)
        return CountAardvarks("xxx") + fmap(len, ListWombats(1000000))  #323 (line in Coconut source)


    assert unIO(runHaxl(env, known())) == 6  #325 (line in Coconut source)
    failing = (  #326 (line in Coconut source)
        (seqM)(  #328 (line in Coconut source)
        cacheRequest(CountAardvarks("yyy"), except_(NotFound("yyy"))),  #327 (line in Coconut source)
        CountAardvarks("yyy")))  #328 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(env, failing))) == NotFound("yyy")  #330 (line in Coconut source)
    assert raised(  #331 (line in Coconut source)
        lambda: unIO(runHaxl(env, cacheRequest(CountAardvarks("xxx"), Right(4))))  #332 (line in Coconut source)
        ) == DataSourceError("cacheRequest: request is already in the cache")  #333 (line in Coconut source)
    assert unIO(runHaxl(env,  #334 (line in Coconut source)
        (seqM)(dupableCacheRequest(CountAardvarks("xxx"), Right(4)), CountAardvarks("xxx"))  #335 (line in Coconut source)
        )) == 4  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cacheRequest)  #316 (line in Coconut source)


@do  #339 (line in Coconut source)
@_coconut_lazy_annotated  #340 (line in Coconut source)
async def _wombats() -> GenHaxl[T.Any, T.Any, int]:  #340 (line in Coconut source)
    a = await ListWombats(10)  #341 (line in Coconut source)
    b = await ListWombats(20)  #342 (line in Coconut source)
    return pure(len(a) + len(b))  #343 (line in Coconut source)



@pytest.mark.parametrize("cached", [cachedComputation, memo])  #346 (line in Coconut source)
@_coconut_lazy_annotated  #347 (line in Coconut source)
def test_cachedComputation(cached, capsys) -> None:  #347 (line in Coconut source)
    env = exampleEnv()  #348 (line in Coconut source)
    x = cached(CountAardvarks("ababa"), _wombats())  #349 (line in Coconut source)
    tracing = env.with_(flags=env.flags._replace(trace=3))  #350 (line in Coconut source)
    assert unIO(runHaxl(tracing, x + x + CountAardvarks("baba"))) == 62  #351 (line in Coconut source)
    assert _fetches(env) == 3  #352 (line in Coconut source)
    assert "Batch data fetch round: 2 ExampleDataSource sync" in capsys.readouterr().out  #353 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(env, preCacheComputation(CountAardvarks("ababa"), pure(1))))) == (  #354 (line in Coconut source)
        InvalidParameter("preCacheComputation: key is already cached")  #355 (line in Coconut source)
        if cached is cachedComputation  #356 (line in Coconut source)
        else None)  #357 (line in Coconut source)



def test_cacheResult() -> None:  #361 (line in Coconut source)
    env = exampleEnv()  #362 (line in Coconut source)
    ref = unIO(newIORef(0))  #363 (line in Coconut source)
    request = cacheResult(  #364 (line in Coconut source)
        CountAardvarks("ababa"), (seqM)(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), readIORef(ref)))  #365 (line in Coconut source)
    assert unIO(runHaxl(env, request + request)) == 2  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cacheResult)  #361 (line in Coconut source)


def test_failures() -> None:  #370 (line in Coconut source)
    env = exampleEnv()  #371 (line in Coconut source)
    m = try_(liftA2((_coconut.operator.add), ListWombats(1000000), ListWombats(1000001)), FetchError)  #372 (line in Coconut source)
    assert unIO(runHaxl(env, m)) == Left(FetchError("too large"))  #373 (line in Coconut source)
    assert [  #374 (line in Coconut source)
        s.fetchFailures for s in unIO(readIORef(env.statsRef)).fetches  #375 (line in Coconut source)
        if (isinstance)(s, FetchBatch)] == [2,]  #376 (line in Coconut source)
    unIO(runHaxl(env, try_(CountAardvarks("BANG4"))))  #378 (line in Coconut source)
    (last, *_) = unIO(readIORef(env.statsRef)).fetches  #379 (line in Coconut source)
    assert (  #380 (line in Coconut source)
        (isinstance)(last, FetchBatch)  #381 (line in Coconut source)
        and (last.fetchFailures, last.fetchIgnoredFailures) == (0, 1))  #382 (line in Coconut source)

    results = [unIO(runHaxl(env, try_(CountAardvarks(s)))) for s in ("BANG", "BANG2")]  #385 (line in Coconut source)
    assert [repr(r.x) for r in results] == ["ValueError('BANG')", "ValueError('BANG2')"]  #386 (line in Coconut source)

    # an asynchronous exception isn't caught
    killed = try_(fmap(len, ListWombats(100)) + CountAardvarks("BANG3"))  #389 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runHaxl(exampleEnv(), killed))), ThreadKilled)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures)  #370 (line in Coconut source)


def test_dumpCache() -> None:  #393 (line in Coconut source)
    env = exampleEnv()  #394 (line in Coconut source)
    unIO(  #395 (line in Coconut source)
        runHaxl(  #396 (line in Coconut source)
            env,  #397 (line in Coconut source)
            (seqM)(try_(CountAardvarks("BANG4")),  #398 (line in Coconut source)
                ((pair)(CountAardvarks("xaxaxa"), ListWombats(3))))))  #399 (line in Coconut source)
    assert sorted(unIO(runHaxl(env, dumpCacheAsHaskell)).splitlines()) == [  #403 (line in Coconut source)
        '  cacheRequest (CountAardvarks "BANG4") (except (NotFound "BANG4"))',  #404 (line in Coconut source)
        '  cacheRequest (CountAardvarks "xaxaxa") (Right (3))',  #405 (line in Coconut source)
        "  cacheRequest (ListWombats 3) (Right ([1,2,3]))",  #406 (line in Coconut source)
        "loadCache :: GenHaxl u w ()",  #407 (line in Coconut source)
        "loadCache = do"]  #408 (line in Coconut source)
    program = unIO(runHaxl(env, dumpCacheAsCoconut))  #410 (line in Coconut source)
    load = exec_(program)["loadCache"]  #411 (line in Coconut source)
    empty = unIO(emptyEnv(()))  #412 (line in Coconut source)
    unIO(runHaxl(empty, load()))  #413 (line in Coconut source)
    assert (  #414 (line in Coconut source)
        unIO(runHaxl(empty, CountAardvarks("xaxaxa") + fmap(len, ListWombats(3)))) == 6)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dumpCache)  #393 (line in Coconut source)


def exec_(program: str) -> dict[str, T.Any]:  #419 (line in Coconut source)
    api = pytest.importorskip("coconut.api")  #420 (line in Coconut source)
    state = api.get_state(False)  #421 (line in Coconut source)
    api.setup(state=state, target="sys")  #422 (line in Coconut source)
    scope = globals() | {}  #423 (line in Coconut source)
    exec(api.parse(program, "lenient", state), scope)  #424 (line in Coconut source)
    return scope  #425 (line in Coconut source)


# MemoizationTests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exec_)  #419 (line in Coconut source)


@do  #431 (line in Coconut source)
@_coconut_lazy_annotated  #432 (line in Coconut source)
async def _twice(m: T.Any) -> GenHaxl[T.Any, T.Any, T.Any]:  #432 (line in Coconut source)
    x = await m  #433 (line in Coconut source)
    y = await m  #434 (line in Coconut source)
    return pure((x, y))  #435 (line in Coconut source)



def test_memo() -> None:  #438 (line in Coconut source)
    env = exampleEnv()  #439 (line in Coconut source)
    wombats = unIO(runHaxl(env, ListWombats(100)))  #440 (line in Coconut source)
    twice = lambda memoVar: _twice(runMemo(memoVar))  #441 (line in Coconut source)
    assert unIO(runHaxl(env, (bind)(newMemoWith(ListWombats(100)), twice))) == (  #442 (line in Coconut source)
        wombats, wombats)  #443 (line in Coconut source)

    ref = unIO(newIORef(0))  #446 (line in Coconut source)
    impure = unsafeLiftIO((seqM)(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), readIORef(ref)))  #447 (line in Coconut source)
    assert unIO(runHaxl(env, (bind)(newMemoWith(impure), twice))) == (1, 1)  #448 (line in Coconut source)
    assert unIO(runHaxl(env, (bind)(memoize(impure), _twice))) == (2, 2)  #449 (line in Coconut source)

    @do  #451 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"GenHaxl": lambda: not TYPE_CHECKING and GenHaxl, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #452 (line in Coconut source)
    async def dependent() -> GenHaxl[T.Any, T.Any, int]:  #452 (line in Coconut source)
        f = await newMemo  #453 (line in Coconut source)
        g = await newMemo  #454 (line in Coconut source)
        await prepareMemo(f, pure(42))  #455 (line in Coconut source)
        await prepareMemo(g, fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), runMemo(f)))  #456 (line in Coconut source)
        a = await runMemo(f)  #457 (line in Coconut source)
        b = await runMemo(g)  #458 (line in Coconut source)
        return pure(a + b)  #459 (line in Coconut source)


    assert unIO(runHaxl(env, dependent())) == 85  #461 (line in Coconut source)
    assert raised(  #462 (line in Coconut source)
        lambda: unIO(runHaxl(env, (bind)(newMemo, runMemo)))  #463 (line in Coconut source)
        ) == CriticalError("Attempting to run empty memo.")  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_memo)  #438 (line in Coconut source)


def test_memoize_functions() -> None:  #467 (line in Coconut source)
    env = exampleEnv()  #468 (line in Coconut source)
    ref = unIO(newIORef([]))  #469 (line in Coconut source)

    @_coconut_tco  #471 (line in Coconut source)
    def noted(*args):  #471 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(unsafeLiftIO(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: [args,]}, 2, ())))), pure(sum(args)))  #472 (line in Coconut source)


    @do  #474 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"GenHaxl": lambda: not TYPE_CHECKING and GenHaxl, "T": lambda: not TYPE_CHECKING and T})  #475 (line in Coconut source)
    async def both() -> GenHaxl[T.Any, T.Any, T.Any]:  #475 (line in Coconut source)
        f = await memoize1(noted)  #476 (line in Coconut source)
        g = await memoize2(noted)  #477 (line in Coconut source)
        return sequence([f(1), f(2), f(1), g(1, 2), g(2, 1), g(1, 2)])  #478 (line in Coconut source)


    assert unIO(runHaxl(env, both())) == [1, 2, 1, 3, 3, 3]  #480 (line in Coconut source)
    assert unIO(readIORef(ref)) == [(1,), (2,), (1, 2), (2, 1)]  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_memoize_functions)  #467 (line in Coconut source)


def test_deep() -> None:  #484 (line in Coconut source)
    env = exampleEnv()  #485 (line in Coconut source)
    # a memoized function that needs itself, many times
    known = lambda x: GenHaxl(const(Done(x)))  #487 (line in Coconut source)
    fib = lambda n: known(n) if n < 2 else memo(("fib", n), fib(n - 1) + fib(n - 2))  #488 (line in Coconut source)
    @_coconut_tco  #489 (line in Coconut source)
    def _coconut_lambda_0(n: int):  #489 (line in Coconut source)
        return _coconut_tail_call_of((bind))(known(1), const(fib(n)))  #489 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #489 (line in Coconut source)



    lazily = _coconut_lambda_0  #489 (line in Coconut source)
    assert unIO(runHaxl(env, lazily(20))) == 6765  #490 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    def _coconut_lambda_1(n: int):  #491 (line in Coconut source)
        return _coconut_tail_call_of(memo)(  #491 (line in Coconut source)
            ("count", n), (bind)(known(()), (lambda _: known(0) if n == 0 else counting(n - 1) + 1)))  #492 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"int": lambda: int})  #491 (line in Coconut source)



    counting = _coconut_lambda_1  #491 (line in Coconut source)
    assert unIO(runHaxl(env, counting(5000))) == 5000  #494 (line in Coconut source)

    # and many requests, at the same time and one after another
    wide = unIO(runHaxl(env, mapM(ListWombats, list(range(3000)))))  #497 (line in Coconut source)
    assert [len(xs) for xs in wide] == list(range(3000))  #498 (line in Coconut source)
    assert numFetches(unIO(readIORef(env.statsRef))) == 3000  #499 (line in Coconut source)
    @_coconut_tco  #500 (line in Coconut source)
    def _coconut_lambda_2(n: int):  #500 (line in Coconut source)
        if n == 0:  #500 (line in Coconut source)
            return _coconut_tail_call_of(pure)(0)  #500 (line in Coconut source)
        return _coconut_tail_call_of((bind))(ListWombats(n + 5000),  #500 (line in Coconut source)
            (lambda _: chain(n - 1)))  #501 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"int": lambda: int})  #500 (line in Coconut source)



    chain = _coconut_lambda_2  #500 (line in Coconut source)
    assert unIO(runHaxl(env, chain(1000))) == 0  #503 (line in Coconut source)


# WriteTests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep)  #484 (line in Coconut source)


class SimpleWrite(_coconut.NamedTuple("SimpleWrite", [("text", 'str')])):  #509 (line in Coconut source)
    __slots__ = ()  #509 (line in Coconut source)
    _coconut_is_data = True  #509 (line in Coconut source)
    __match_args__ = ('text',)  #509 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #509 (line in Coconut source)
    def __eq__(self, other):  #509 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #509 (line in Coconut source)
    def __hash__(self):  #509 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #509 (line in Coconut source)
    if not TYPE_CHECKING:  #509 (line in Coconut source)
        text: str  #509 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #509 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #509 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #509 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #509 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #509 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #509 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #509 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #509 (line in Coconut source)


@do  #512 (line in Coconut source)
@_coconut_lazy_annotated  #513 (line in Coconut source)
async def innerWrite() -> GenHaxl[T.Any, T.Any, int]:  #513 (line in Coconut source)
    await tellWrite("inner")  #514 (line in Coconut source)
    return pure(0)  #515 (line in Coconut source)



@do  #518 (line in Coconut source)
@_coconut_lazy_annotated  #519 (line in Coconut source)
async def outerWrite() -> GenHaxl[T.Any, T.Any, int]:  #519 (line in Coconut source)
    await tellWrite("outer1")  #520 (line in Coconut source)
    inner = await newMemoWith(innerWrite())  #521 (line in Coconut source)
    await runMemo(inner)  #522 (line in Coconut source)
    await runMemo(inner)  #523 (line in Coconut source)
    await tellWrite("outer2")  #524 (line in Coconut source)
    return pure(1)  #525 (line in Coconut source)



@do  #528 (line in Coconut source)
@_coconut_lazy_annotated  #529 (line in Coconut source)
async def nonMemoWrites() -> GenHaxl[T.Any, T.Any, int]:  #529 (line in Coconut source)
    await tellWrite("inner")  #530 (line in Coconut source)
    await tellWriteNoMemo("inner not memo")  #531 (line in Coconut source)
    return pure(0)  #532 (line in Coconut source)



def _written(m: T.Any, env: T.Any=None) -> (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[str]]):  #535 (line in Coconut source)
    x, writes = unIO(runHaxlWithWrites((unIO(emptyEnv(())) if env is None else env), m))  #536 (line in Coconut source)
    return (x, flattenWT(writes))  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #535 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def _repeated(n: int, m: T.Any) -> T.Any:  #540 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newMemoWith(m),  #540 (line in Coconut source)
        (lambda var: sequence([runMemo(var),] * n)))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeated)  #540 (line in Coconut source)


def test_writes() -> None:  #545 (line in Coconut source)
    assert _written(sequence([innerWrite(),] * 4)) == ([0,] * 4, ["inner",] * 4)  #546 (line in Coconut source)
    assert _written(_repeated(4, innerWrite())) == ([0,] * 4, ["inner",] * 4)  #547 (line in Coconut source)
    assert _written(  #548 (line in Coconut source)
        (bind)(  #550 (line in Coconut source)
        newMemoWith(innerWrite()),  #549 (line in Coconut source)
        (lambda v: sequence([(seqAr)(innerWrite(), runMemo(v)),] * 4)))) == (  #550 (line in Coconut source)
        [0,] * 4, ["inner",] * 8)  #551 (line in Coconut source)
    assert _written(_repeated(4, outerWrite())) == (  #552 (line in Coconut source)
        [1,] * 4, ["outer1", "inner", "inner", "outer2"] * 4)  #553 (line in Coconut source)
    assert _written(sequence([nonMemoWrites(),] * 4)) == (  #555 (line in Coconut source)
        [0,] * 4, ["inner",] * 4 + ["inner not memo",] * 4)  #556 (line in Coconut source)
    assert _written(_repeated(4, nonMemoWrites())) == (  #558 (line in Coconut source)
        [0,] * 4, ["inner",] * 4 + ["inner not memo",])  #559 (line in Coconut source)

    env = unIO(emptyEnv(()))  #562 (line in Coconut source)
    assert _written(nonMemoWrites(), env)[1] == ["inner", "inner not memo"]  #563 (line in Coconut source)
    assert _written(pure(1), env) == (1, [])  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writes)  #545 (line in Coconut source)


def test_mapWrites() -> None:  #567 (line in Coconut source)
    loud = _coconut_lambda_partial(mapWrites, _coconut_lambda_partial(mapWriteTree, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))))  #568 (line in Coconut source)
    assert _written(loud(nonMemoWrites())) == (0, ["INNER", "INNER NOT MEMO"])  #569 (line in Coconut source)
    assert _written((seqM)(outerWrite(), loud(outerWrite())))[1] == [  #570 (line in Coconut source)
        "outer1", "inner", "inner", "outer2", "OUTER1", "INNER", "INNER", "OUTER2"]  #571 (line in Coconut source)
    memoized = newMemoWith(nonMemoWrites())  #573 (line in Coconut source)
    assert _written((bind)(memoized, (lambda v: (seqM)(loud(runMemo(v)), runMemo(v)))))[1] == [  #574 (line in Coconut source)
        "INNER", "inner", "INNER NOT MEMO"]  #575 (line in Coconut source)
    assert _written((bind)(memoized, (lambda v: (seqM)(runMemo(v), loud(runMemo(v))))))[1] == [  #577 (line in Coconut source)
        "inner", "INNER", "inner not memo"]  #578 (line in Coconut source)
    assert _written(loud(pure(0))) == (0, [])  #580 (line in Coconut source)
    result, writes = _written(  #581 (line in Coconut source)
        loud(try_((seqM)(nonMemoWrites(), throw(NotFound("exception"))))))  #582 (line in Coconut source)
    assert (result, writes) == (Left(NotFound("exception")), ["INNER", "INNER NOT MEMO"])  #584 (line in Coconut source)
    expected = ["INNER", "INNER NOT MEMO"]  #585 (line in Coconut source)
    assert _written(loud((seqM)(nonMemoWrites(), CountAardvarks("aa"))), exampleEnv()) == (  #586 (line in Coconut source)
        2, expected)  #587 (line in Coconut source)
    assert _written(  #589 (line in Coconut source)
        loud((bind)(CountAardvarks("aa"), (lambda n: fmap(const(n), nonMemoWrites())))),  #590 (line in Coconut source)
        exampleEnv()  #591 (line in Coconut source)
        ) == (2, expected)  #592 (line in Coconut source)


# ParallelTests, and ways of fetching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapWrites)  #567 (line in Coconut source)


class Sleep(_coconut.NamedTuple("Sleep", [("ms", 'int')]), ConcurrentIO[int]):  #598 (line in Coconut source)
    __slots__ = ()  #598 (line in Coconut source)
    _coconut_is_data = True  #598 (line in Coconut source)
    __match_args__ = ('ms',)  #598 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #598 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #598 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #598 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #598 (line in Coconut source)
    def __eq__(self, other):  #598 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #598 (line in Coconut source)
    def __hash__(self):  #598 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #598 (line in Coconut source)
    if not TYPE_CHECKING:  #598 (line in Coconut source)
        ms: int  #598 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #598 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #598 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #598 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #598 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #598 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ms,) = _coconut.data_field_getters(1)  #598 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #598 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #598 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #598 (line in Coconut source)
        __iter_getitem__ = None  #598 (line in Coconut source)

    @_coconut_tco  #599 (line in Coconut source)
    def __performIO__(self) -> IO[int]:  #599 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(threadDelay(self.ms * 1000), pure(self.ms))  #599 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ms',))  #599 (line in Coconut source)

@_coconut_tco  #602 (line in Coconut source)
def _sleepEnv() -> Env[T.Any, T.Any]:  #602 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #602 (line in Coconut source)
        (bind)  #604 (line in Coconut source)
        (  #602 (line in Coconut source)
        mkConcurrentIOState,  #603 (line in Coconut source)
        (lambda state: initEnv(stateSet(ConcurrentIO, state, stateEmpty), ()))))  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sleepEnv)  #602 (line in Coconut source)


def test_concurrent() -> None:  #608 (line in Coconut source)
    sleepReturn = lambda x, ms: fmap(const(x), Sleep(ms))  #609 (line in Coconut source)
    start = time.monotonic()  #610 (line in Coconut source)
    assert unIO(runHaxl(_sleepEnv(), Sleep(150) + Sleep(200) + Sleep(100))) == 450  #611 (line in Coconut source)
    assert time.monotonic() - start < 0.4  #612 (line in Coconut source)
    assert unIO(runHaxl(  #613 (line in Coconut source)
        _sleepEnv(),  #614 (line in Coconut source)
        (pOr)((pOr)(sleepReturn(False, 5), sleepReturn(False, 10)), sleepReturn(False, 20))  #615 (line in Coconut source)
        )) is False  #616 (line in Coconut source)
    assert unIO(runHaxl(_sleepEnv(), sequence([  #617 (line in Coconut source)
        (pOr)(sleepReturn(False, 10), sleepReturn(False, 11)),  #618 (line in Coconut source)
        (pOr)(sleepReturn(False, 12), sleepReturn(True, 13)),  #619 (line in Coconut source)
        (pOr)(sleepReturn(True, 14), sleepReturn(False, 15)),  #620 (line in Coconut source)
        (pOr)(sleepReturn(True, 16), sleepReturn(True, 17))  #621 (line in Coconut source)
        ]))) == [False, True, True, True]  #622 (line in Coconut source)
    # the first True is enough
    began = time.monotonic()  #624 (line in Coconut source)
    assert (  #625 (line in Coconut source)
        unIO(runHaxl(_sleepEnv(), (pOr)(sleepReturn(True, 3000), sleepReturn(True, 20))))  #626 (line in Coconut source)
        is True)  #627 (line in Coconut source)
    assert time.monotonic() - began < 2  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_concurrent)  #608 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #632 (line in Coconut source)
class Work(DataSource[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #632 (line in Coconut source)
    """Things to work out, whose state is a way of fetching them, given a function."""  #633 (line in Coconut source)

    @staticmethod  #635 (line in Coconut source)
    def __fetch__(state: T.Any, flags: Flags, user: T.Any) -> PerformFetch:  #636 (line in Coconut source)
        return state  #636 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #636 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #636 (line in Coconut source)

class SumTo(_coconut.NamedTuple("SumTo", [("n", 'int')]), Work[int]):  #639 (line in Coconut source)
    __slots__ = ()  #639 (line in Coconut source)
    _coconut_is_data = True  #639 (line in Coconut source)
    __match_args__ = ('n',)  #639 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #639 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #639 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #639 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #639 (line in Coconut source)
    def __eq__(self, other):  #639 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #639 (line in Coconut source)
    def __hash__(self):  #639 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #639 (line in Coconut source)
    if not TYPE_CHECKING:  #639 (line in Coconut source)
        n: int  #639 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #639 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #639 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #639 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #639 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #639 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #639 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #639 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #639 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #639 (line in Coconut source)
        __iter_getitem__ = None  #639 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #639 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def _answer(req: T.Any) -> IO[int]:  #642 (line in Coconut source)
    if req.n < 0:  #643 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(NotFound(show(req)))  #644 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: sum(range(req.n + 1)))  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #642 (line in Coconut source)


@do  #648 (line in Coconut source)
@_coconut_lazy_annotated  #649 (line in Coconut source)
async def _enqueue(jobs: MVar[T.Any], req: T.Any) -> IO[T.Any]:  #649 (line in Coconut source)
    var = await newEmptyMVar  #650 (line in Coconut source)
    await modifyMVar_(  #651 (line in Coconut source)
        jobs, lambda js: pure([*js, (bind)(tryWithRethrow(_answer(req)), _coconut_partial(putMVar, var))]))  #652 (line in Coconut source)
    return pure(takeMVar(var))  #654 (line in Coconut source)



@_coconut_tco  #657 (line in Coconut source)
def _process(jobs: MVar[T.Any]) -> IO[T.Any]:  #657 (line in Coconut source)
    return _coconut_tail_call_of((bind))(swapMVar(jobs, []), _coconut_partial(mapM_, ident))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_process)  #657 (line in Coconut source)


_nothing: IO[T.Any] = (asTypeOf)(pure(()), _answer(SumTo(1)))  #660 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #660 (line in Coconut source)
@_coconut_tco  #661 (line in Coconut source)
def _coconut_lambda_3(use: T.Any):  #661 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newMVar([]), use)  #661 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3)  #661 (line in Coconut source)



_withJobs = _coconut_lambda_3  #661 (line in Coconut source)


def test_ways_of_fetching() -> None:  #664 (line in Coconut source)
    ways: _coconut.typing.Sequence[PerformFetch] = [  #665 (line in Coconut source)
        syncFetch(_withJobs, _process, _enqueue),  #666 (line in Coconut source)
        asyncFetch(_withJobs, _process, _enqueue),  #667 (line in Coconut source)
        asyncFetchWithDispatch(_withJobs, _process, const(_nothing), _enqueue),  #668 (line in Coconut source)
        asyncFetchAcquireRelease(  #669 (line in Coconut source)
            newMVar([]), const(_nothing), _process, const(_nothing), _enqueue),  #670 (line in Coconut source)
        backgroundFetchSeq(_coconut_forward_compose(_answer, tryWithRethrow)),  #672 (line in Coconut source)
        backgroundFetchPar(_coconut_forward_compose(_answer, tryWithRethrow)),  #673 (line in Coconut source)
        backgroundFetchAcquireReleaseMVar(  #674 (line in Coconut source)
            newMVar([]),  #675 (line in Coconut source)
            const(_nothing),  #676 (line in Coconut source)
            lambda _, var: void(tryPutMVar(var, ())),  #677 (line in Coconut source)
            _process,  #678 (line in Coconut source)
            _enqueue)]  #679 (line in Coconut source)
    envs = [unIO(initEnv(stateSet(Work, way, stateEmpty), ())) for way in ways]  #682 (line in Coconut source)
    m = (pair)(mapM(SumTo, [1, 10, 100]), try_(SumTo(-1)))  #683 (line in Coconut source)
    expected = ([1, 55, 5050], Left(NotFound("SumTo (-1)")))  #684 (line in Coconut source)
    assert [unIO(runHaxl(env, m)) for env in envs] == [expected,] * len(ways)  #685 (line in Coconut source)
    assert (  #686 (line in Coconut source)
        [unIO(runHaxl(_reporting(env), fmap(sum, mapM(SumTo, [3, 4])))) for env in envs]  #687 (line in Coconut source)
        == [16,] * len(ways))  #688 (line in Coconut source)
    assert [_fetches(env) for env in envs] == [2,] * len(ways)  #690 (line in Coconut source)

    stub = unIO(initEnv(stateSet(Work, stubFetch(_coconut_forward_compose(show, FetchError)), stateEmpty), ()))  #692 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(stub, SumTo(3)))) == FetchError("SumTo 3")  #693 (line in Coconut source)
    missing = unIO(emptyEnv(()))  #694 (line in Coconut source)
    assert raised(lambda: unIO(runHaxl(missing, SumTo(3)))) == DataSourceError(  #695 (line in Coconut source)
        "data source not initialized: Work: SumTo 3")  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ways_of_fetching)  #664 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #700 (line in Coconut source)
class Forgetful(DataSource[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #700 (line in Coconut source)
    """A data source that never answers."""  #701 (line in Coconut source)

    @staticmethod  #703 (line in Coconut source)
    @_coconut_tco  #704 (line in Coconut source)
    def __fetch__(state: T.Any, flags: Flags, user: T.Any) -> PerformFetch:  #704 (line in Coconut source)
        return _coconut_tail_call_of(SyncFetch)(const(_nothing))  #705 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #705 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #705 (line in Coconut source)

class Anything(_coconut.collections.namedtuple("Anything", ()), Forgetful[int]):  #708 (line in Coconut source)
    __slots__ = ()  #708 (line in Coconut source)
    _coconut_is_data = True  #708 (line in Coconut source)
    __match_args__ = ()  #708 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #708 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #708 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #708 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #708 (line in Coconut source)
    def __eq__(self, other):  #708 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #708 (line in Coconut source)
    def __hash__(self):  #708 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #708 (line in Coconut source)
    if not TYPE_CHECKING:  #708 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #708 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #708 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #708 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #708 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #708 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #708 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #708 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #708 (line in Coconut source)
        __iter_getitem__ = None  #708 (line in Coconut source)



def test_no_answer() -> None:  #711 (line in Coconut source)
    env = unIO(initEnv(stateSet(Forgetful, (), stateEmpty), ()))  #712 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runHaxl(env, Anything()))), LogicBug)  #713 (line in Coconut source)


# Flags, profiles, and exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_answer)  #711 (line in Coconut source)


def test_flags() -> None:  #719 (line in Coconut source)
    assert show(defaultReportFlags) == "00000"  #720 (line in Coconut source)
    assert show(profilingReportFlags) == "00111"  #721 (line in Coconut source)
    labels = setReportFlag(ReportExceptionLabelStack(), defaultReportFlags)  #722 (line in Coconut source)
    assert reports(ReportProfiling(), labels)  #723 (line in Coconut source)
    assert not reports(  #724 (line in Coconut source)
        ReportExceptionLabelStack(), clearReportFlag(ReportProfiling(), labels))  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_flags)  #719 (line in Coconut source)


def test_profile() -> None:  #729 (line in Coconut source)
    env = exampleEnv()  #730 (line in Coconut source)
    flags = env.flags._replace(report=reduce(  #731 (line in Coconut source)
        flip(setReportFlag),  #732 (line in Coconut source)
        [ReportFetchStats(), ReportFetchStack(), ReportExceptionLabelStack()],  #733 (line in Coconut source)
        defaultReportFlags))  #734 (line in Coconut source)
    profiled = env.with_(flags=flags)  #736 (line in Coconut source)
    m = withLabel(  #737 (line in Coconut source)
        "outer",  #738 (line in Coconut source)
        withLabel("inner", CountAardvarks("a")) + memo("w", _wombats()) + memo(  #739 (line in Coconut source)
            "w", _wombats()))  #740 (line in Coconut source)
    assert unIO(runHaxl(profiled, m)) == 61  #743 (line in Coconut source)
    p = unIO(readIORef(env.profRef))  #744 (line in Coconut source)
    assert p.profileTree == {("MAIN", 0): 0, ("outer", 0): 1, ("inner", 1): 2}  #745 (line in Coconut source)
    assert {key: d.profileLabelHits for key, d in p.profile.items()} == {  #746 (line in Coconut source)
        0: 0, 1: 1, 2: 1}  #747 (line in Coconut source)
    assert len(p.profile[2].profileFetches) == 1  #749 (line in Coconut source)
    assert [m.profileMemoWasCached for m in p.profile[1].profileMemos] == [True, False]  #750 (line in Coconut source)
    calls = [  #751 (line in Coconut source)
        s for s in unIO(readIORef(env.statsRef)).fetches if (isinstance)(s, FetchCall)]  #752 (line in Coconut source)
    assert ['CountAardvarks "a"', ["inner", "outer", "MAIN"]] in [  #754 (line in Coconut source)
        [c.fetchReq, list(c.fetchStack)] for c in calls]  #755 (line in Coconut source)

    exc = raised(  #758 (line in Coconut source)
        lambda: unIO(  #759 (line in Coconut source)
            runHaxl(profiled, withLabel("a", withLabel("b", throw(NotFound("x")))))))  #760 (line in Coconut source)
    assert str(exc) == "x\n  MAIN\n  a\n  b"  #763 (line in Coconut source)
    assert decode(dict[str, T.Any], encode(exc)) == Just({  #764 (line in Coconut source)
        "stack": ["MAIN", "a", "b"],  #765 (line in Coconut source)
        "type": "LogicError",  #766 (line in Coconut source)
        "name": "NotFound",  #767 (line in Coconut source)
        "txt": 'NotFound "x"'})  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_profile)  #729 (line in Coconut source)


def test_exception_kinds() -> None:  #772 (line in Coconut source)
    run = lambda m: unIO(runHaxl(exampleEnv(), m))  #773 (line in Coconut source)
    assert run(catchAny(throw(NotFound("x")), pure(1))) == 1  #774 (line in Coconut source)
    assert run(catchAny(throw(FetchError("x")), pure(1))) == 1  #775 (line in Coconut source)
    assert (  #776 (line in Coconut source)
        raised(lambda: run(catchAny(throw(CriticalError("x")), pure(1))))  #777 (line in Coconut source)
        == CriticalError("x"))  #778 (line in Coconut source)
    @_coconut_tco  #780 (line in Coconut source)
    def _coconut_lambda_4(e: LogicError):  #781 (line in Coconut source)
        return _coconut_tail_call_of(pure)(show(e))  #781 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #780 (line in Coconut source)
        lambda: {"LogicError": lambda: LogicError})  #781 (line in Coconut source)



    assert (  #780 (line in Coconut source)
        run((catch)(throw(EmptyList("x")), (_coconut_lambda_4)))  #781 (line in Coconut source)
        == 'EmptyList "x"')  #782 (line in Coconut source)
    assert raised(lambda: run((bind)(fail("no"), CountAardvarks))) == MonadFail("no")  #784 (line in Coconut source)

    # exceptions of IO can only be caught if they're made into ones that can
    broken = (bind)(GenHaxl(const(Done(1))), (lambda x: pure(x // 0)))  #787 (line in Coconut source)
    assert (  #788 (line in Coconut source)
        (isinstance)(  #790 (line in Coconut source)
        raised(lambda: run(try_((bind)(CountAardvarks("a"), const(broken))))),  #789 (line in Coconut source)
        ZeroDivisionError))  #790 (line in Coconut source)
    assert (  #792 (line in Coconut source)
        (isLeft)(  #794 (line in Coconut source)
        run(try_(unsafeToHaxlException((bind)(CountAardvarks("a"), const(broken)))))))  #793 (line in Coconut source)
    assert run(tryToHaxlException((bind)(CountAardvarks("a"), const(broken)))) == Left(  #796 (line in Coconut source)
        NonHaxlException(repr(raised(lambda: 1 // 0))))  #797 (line in Coconut source)
    assert run(tryToHaxlException(CountAardvarks("a"))) == Right(1)  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exception_kinds)  #772 (line in Coconut source)


def test_fallback_and_uncached() -> None:  #802 (line in Coconut source)
    env = exampleEnv()  #803 (line in Coconut source)
    fallback = DataCacheLookup(  #804 (line in Coconut source)
        lambda req: IO(  #805 (line in Coconut source)
            lambda: Just(Ok(100, Nothing())) if req == CountAardvarks(  #806 (line in Coconut source)
                "known"  #807 (line in Coconut source)
            ) else Nothing()))  #808 (line in Coconut source)
    other = env.with_(dataCacheFetchFallback=Just(fallback))  #811 (line in Coconut source)
    assert unIO(runHaxl(other, CountAardvarks("known") + CountAardvarks("aa"))) == 102  #812 (line in Coconut source)
    assert (  #813 (line in Coconut source)
        unIO(  #814 (line in Coconut source)
            runHaxl(  #815 (line in Coconut source)
                env,  #816 (line in Coconut source)
                uncachedRequest(CountAardvarks("b")) + uncachedRequest(  #817 (line in Coconut source)
                    CountAardvarks("b"))))  #818 (line in Coconut source)
        == 0)  #822 (line in Coconut source)
    assert _fetches(env) == 4  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fallback_and_uncached)  #802 (line in Coconut source)


def test_withEnv() -> None:  #827 (line in Coconut source)
    env1 = taoEnv(False)  #828 (line in Coconut source)
    other = env1.with_(userEnv={"A": 4})  #829 (line in Coconut source)
    assert (  #830 (line in Coconut source)
        unIO(runHaxl(env1, (pair)(friendCount(id1), withEnv(other, friendCount(id1)))))  #831 (line in Coconut source)
        == (6, 5))  #832 (line in Coconut source)
    assert unIO((bind)(sanitizeEnv(env1), _coconut_complex_partial(runHaxl, {1: friendCount(id1)}, 2, ()))) == 6  #834 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_withEnv)  #827 (line in Coconut source)


def test_applicative_functions() -> None:  #837 (line in Coconut source)
    run = lambda m: unIO(runHaxl(exampleEnv(), m))  #838 (line in Coconut source)
    assert run(filterM(lambda n: fmap((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), (fmap)(len, ListWombats(n))), [1, 2, 3])) == [  #839 (line in Coconut source)
        2, 3]  #840 (line in Coconut source)
    assert run(forM_([1, 2], ListWombats)) == ()  #842 (line in Coconut source)
    assert run(sequence_([ListWombats(1),])) == ()  #843 (line in Coconut source)
    assert run(andThen(ListWombats(1), CountAardvarks("a"))) == 1  #844 (line in Coconut source)
    assert run(2 * CountAardvarks("aa") - 1) == 3  #845 (line in Coconut source)
    assert run(-CountAardvarks("aa") / 4) == -0.5  #846 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicative_functions)  #837 (line in Coconut source)
