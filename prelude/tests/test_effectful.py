#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x82c836ee

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_effectful.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Effectful, mostly from the effectful-core package's documentation."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import IO  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import Unit  #7 (line in Coconut source)
from prelude import alt  #7 (line in Coconut source)
from prelude import empty  #7 (line in Coconut source)
from prelude import fail  #7 (line in Coconut source)
from prelude import mapM_  #7 (line in Coconut source)
from prelude import mappend  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.Control.Monad import forM_  #8 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #8 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #9 (line in Coconut source)
from prelude.Data.Either import isLeft  #10 (line in Coconut source)
from prelude.Data.Map import insert  #11 (line in Coconut source)
from prelude.Data.Map import insertWith  #11 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #12 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #14 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket_  #15 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  #15 (line in Coconut source)
from prelude.Control.Monad.Catch import finally_  #15 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #15 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #16 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #17 (line in Coconut source)
from prelude.Data.IORef import newIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.Effectful import Action  #19 (line in Coconut source)
from prelude.Effectful import Eff  #19 (line in Coconut source)
from prelude.Effectful import Effect  #19 (line in Coconut source)
from prelude.Effectful import runEff  #19 (line in Coconut source)
from prelude.Effectful import runPureEff  #19 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import impose_  #20 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import interpose  #20 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import interpose_  #20 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import interpret  #20 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import interpret_  #20 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import localSeqLend  #20 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import localSeqUnlift  #20 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import localSeqUnliftIO  #20 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import passthrough  #20 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import reinterpret_  #20 (line in Coconut source)
from prelude.Effectful.Dispatch.Dynamic import send  #20 (line in Coconut source)
from prelude.Effectful.Dispatch.Static import evalStaticRep  #33 (line in Coconut source)
from prelude.Effectful.Dispatch.Static import stateStaticRep  #33 (line in Coconut source)
from prelude.Effectful.Error.Static import catchError  #34 (line in Coconut source)
from prelude.Effectful.Error.Static import getCallStack  #34 (line in Coconut source)
from prelude.Effectful.Error.Static import rethrowError  #34 (line in Coconut source)
from prelude.Effectful.Error.Static import runError  #34 (line in Coconut source)
from prelude.Effectful.Error.Static import runErrorNoCallStack  #34 (line in Coconut source)
from prelude.Effectful.Error.Static import runErrorWith  #34 (line in Coconut source)
from prelude.Effectful.Error.Static import throwError  #34 (line in Coconut source)
from prelude.Effectful.Error.Static import tryError  #34 (line in Coconut source)
from prelude.Effectful.Fail import runFail  #44 (line in Coconut source)
from prelude.Effectful.Fail import runFailIO  #44 (line in Coconut source)
from prelude.Effectful.Labeled import Labeled  #45 (line in Coconut source)
from prelude.Effectful.Labeled import labeled  #45 (line in Coconut source)
from prelude.Effectful.Labeled import runLabeled  #45 (line in Coconut source)
from prelude.Effectful.NonDet import OnEmptyKeep  #46 (line in Coconut source)
from prelude.Effectful.NonDet import OnEmptyRollback  #46 (line in Coconut source)
from prelude.Effectful.NonDet import emptyEff  #46 (line in Coconut source)
from prelude.Effectful.NonDet import runNonDet  #46 (line in Coconut source)
from prelude.Effectful.NonDet import sumEff  #46 (line in Coconut source)
from prelude.Effectful.Provider import ProvideWith  #53 (line in Coconut source)
from prelude.Effectful.Provider import Provider  #53 (line in Coconut source)
from prelude.Effectful.Provider import provide_  #53 (line in Coconut source)
from prelude.Effectful.Provider import provideWith_  #53 (line in Coconut source)
from prelude.Effectful.Provider import runProvider_  #53 (line in Coconut source)
from prelude.Effectful.Reader.Static import Reader  #60 (line in Coconut source)
from prelude.Effectful.Reader.Static import ask  #60 (line in Coconut source)
from prelude.Effectful.Reader.Static import asks  #60 (line in Coconut source)
from prelude.Effectful.Reader.Static import local  #60 (line in Coconut source)
from prelude.Effectful.Reader.Static import runReader  #60 (line in Coconut source)
from prelude.Effectful.State.Static.Local import evalState  #61 (line in Coconut source)
from prelude.Effectful.State.Static.Local import execState  #61 (line in Coconut source)
from prelude.Effectful.State.Static.Local import get  #61 (line in Coconut source)
from prelude.Effectful.State.Static.Local import gets  #61 (line in Coconut source)
from prelude.Effectful.State.Static.Local import modify  #61 (line in Coconut source)
from prelude.Effectful.State.Static.Local import modifyM  #61 (line in Coconut source)
from prelude.Effectful.State.Static.Local import put  #61 (line in Coconut source)
from prelude.Effectful.State.Static.Local import runState  #61 (line in Coconut source)
from prelude.Effectful.State.Static.Local import state  #61 (line in Coconut source)
from prelude.Effectful.State.Static.Local import stateM  #61 (line in Coconut source)
from prelude.Effectful.Writer.Static.Local import execWriter  #73 (line in Coconut source)
from prelude.Effectful.Writer.Static.Local import listen  #73 (line in Coconut source)
from prelude.Effectful.Writer.Static.Local import listens  #73 (line in Coconut source)
from prelude.Effectful.Writer.Static.Local import runWriter  #73 (line in Coconut source)
from prelude.Effectful.Writer.Static.Local import tell  #73 (line in Coconut source)
import prelude.Effectful.Labeled.Reader as LR  #80 (line in Coconut source)
import prelude.Effectful.Labeled.State as LS  #81 (line in Coconut source)
import prelude.Effectful.Labeled.Writer as LW  #82 (line in Coconut source)


# An effect of our own:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #88 (line in Coconut source)
class FileSystem(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #88 (line in Coconut source)
    """Reading and writing files."""  #89 (line in Coconut source)


class ReadFile(_coconut.NamedTuple("ReadFile", [("path", 'str')]), FileSystem[str]):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('path',)  #92 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        path: str  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #92 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #92 (line in Coconut source)
        __iter_getitem__ = None  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #92 (line in Coconut source)


class WriteFile(_coconut.NamedTuple("WriteFile", [("path", 'str'), ("contents", 'str')]), FileSystem[Unit]):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('path', 'contents')  #95 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        path: str  #95 (line in Coconut source)
        contents: str  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, contents,) = _coconut.data_field_getters(2)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #95 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #95 (line in Coconut source)
        __iter_getitem__ = None  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'contents'))  #95 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def in_memory(op: _coconut.typing.Union[ReadFile, WriteFile]) -> Eff[T.Any]:  #98 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #98 (line in Coconut source)
            if _coconut.isinstance(op, ReadFile) or _coconut.isinstance(op, WriteFile):  #98 (line in Coconut source)
                pass  #98 (line in Coconut source)
            else:  #98 (line in Coconut source)
                _coconut.match_must_be_total(op)  #98 (line in Coconut source)
        if _coconut.isinstance(op, ReadFile):  #100 (line in Coconut source)
            _coconut_case_path_0 = op.path  #100 (line in Coconut source)
            return (_coconut_op_U3e_U3e_U3e_U3d)(gets(_coconut.operator.methodcaller("get", _coconut_case_path_0)), (lambda found: (  #100 (line in Coconut source)
                throwError(f"File not found: {_coconut_case_path_0}") if found is None else pure(found))))  #101 (line in Coconut source)
        if _coconut.isinstance(op, WriteFile):  #103 (line in Coconut source)
            _coconut_case_path_1 = op.path  #103 (line in Coconut source)
            contents = op.contents  #103 (line in Coconut source)
            return modify(_coconut_partial(insert, _coconut_case_path_1, contents))  #103 (line in Coconut source)


        raise _coconut.NotImplementedError  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[ReadFile, WriteFile]', "return": 'Eff[T.Any]'})  #98 (line in Coconut source)
    def in_memory(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ReadFile):  #100 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, ReadFile, 'ReadFile', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_1[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                path = _coconut_match_set_name_path  #100 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(gets(_coconut.operator.methodcaller("get", path)), (lambda found: (  #100 (line in Coconut source)
                    throwError(f"File not found: {path}") if found is None else pure(found))))  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, WriteFile):  #103 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, WriteFile, 'WriteFile', 2)  #103 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_3[0]  #103 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_3[1]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                path = _coconut_match_set_name_path  #103 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #103 (line in Coconut source)

                return _coconut_tail_call_of(modify)(_coconut_partial(insert, path, contents))  #103 (line in Coconut source)



        if _coconut_match_check_0 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def in_memory', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




@_coconut_tco  #106 (line in Coconut source)
def runFileSystemPure(files: T.Mapping[str, str], m: Action[T.Any]) -> Eff[T.Any]:  #106 (line in Coconut source)
    return _coconut_tail_call_of(reinterpret_)(_coconut_partial(evalState, files), FileSystem, in_memory, m)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFileSystemPure)  #106 (line in Coconut source)


@do  #110 (line in Coconut source)
@_coconut_lazy_annotated  #111 (line in Coconut source)
async def shout(path: str) -> Eff[int]:  #111 (line in Coconut source)
    contents = await ReadFile(path)  #112 (line in Coconut source)
    await WriteFile(path, contents.upper())  #113 (line in Coconut source)
    new = await ReadFile(path)  #114 (line in Coconut source)
    return pure(len(new) if new.isupper() else 0)  #115 (line in Coconut source)



def test_dynamic() -> None:  #118 (line in Coconut source)
    assert ((  #119 (line in Coconut source)
            (runPureEff)(  #124 (line in Coconut source)
            (runErrorNoCallStack)(  #123 (line in Coconut source)
            (runFileSystemPure)({"a": "hello"},  #122 (line in Coconut source)
            shout("a")))))  #121 (line in Coconut source)
        == Right(5))  #126 (line in Coconut source)
    assert ((runPureEff)((runErrorNoCallStack)((runFileSystemPure)({"a": "hello"}, shout("b"))))) == Left(  #128 (line in Coconut source)
        "File not found: b")  #129 (line in Coconut source)
    # the handler's own State isn't the program's
    mixed = (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(shout("a"), put("mine")), ReadFile("a"))  #132 (line in Coconut source)
    assert ((  #133 (line in Coconut source)
            (runPureEff)(  #139 (line in Coconut source)
            (runErrorNoCallStack)(  #138 (line in Coconut source)
            (runState)("yours",  #137 (line in Coconut source)
            (runFileSystemPure)({"a": "hello"}, mixed)))))  #136 (line in Coconut source)
        == Right(("HELLO", "mine")))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dynamic)  #118 (line in Coconut source)


def test_operations_are_actions() -> None:  #145 (line in Coconut source)
    lengths = (  #146 (line in Coconut source)
        (runPureEff)(  #150 (line in Coconut source)
        (runErrorNoCallStack)(  #149 (line in Coconut source)
        (runFileSystemPure)({"a": "hello"},  #148 (line in Coconut source)
        fmap(len, ReadFile("a"))))))  #147 (line in Coconut source)
    assert lengths == Right(5)  #152 (line in Coconut source)
    either_file = (interpret_)(  #153 (line in Coconut source)
        FileSystem, lambda op: pure(op.path) if op.path == "a" else empty,  #154 (line in Coconut source)
        ((alt)(ReadFile("b"), ReadFile("a"))))  #153 (line in Coconut source)
    assert ((runPureEff)((runNonDet)(OnEmptyKeep(), either_file))) == Right("a")  #156 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def _coconut_lambda_0(exc: KeyError):  #157 (line in Coconut source)
        return _coconut_tail_call_of(pure)("caught")  #157 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"KeyError": lambda: KeyError})  #157 (line in Coconut source)



    caught = (interpret_)(  #157 (line in Coconut source)
        FileSystem, lambda op: throwM(KeyError(op.path)),  #158 (line in Coconut source)
        catch(ReadFile("a"), _coconut_lambda_0))  #157 (line in Coconut source)
    assert unIO(runEff(caught)) == "caught"  #160 (line in Coconut source)
    assert (  #161 (line in Coconut source)
        unIO(  #162 (line in Coconut source)
            runEff((  #163 (line in Coconut source)
                interpret_)(FileSystem, lambda _: pure(""), ((_coconut_op_U3e_U3e_U3e)(  #165 (line in Coconut source)
                ReadFile("a"), liftIO(IO(lambda: 1)))))))  #164 (line in Coconut source)
        == 1)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_operations_are_actions)  #145 (line in Coconut source)


def test_no_handler() -> None:  #172 (line in Coconut source)
    with pytest.raises(Exception, match="no handler for FileSystem"):  #173 (line in Coconut source)
        runPureEff(ReadFile("a"))  #174 (line in Coconut source)
    with pytest.raises(Exception, match="no handler for State"):  #175 (line in Coconut source)
        runPureEff(get)  #176 (line in Coconut source)
    with pytest.raises(Exception, match="runEff"):  #177 (line in Coconut source)
        runPureEff(liftIO(IO(lambda: 1)))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_handler)  #172 (line in Coconut source)


def test_interpose() -> None:  #181 (line in Coconut source)
    log = unIO(newIORef([]))  #182 (line in Coconut source)

    @do  #184 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"FileSystem": lambda: not TYPE_CHECKING and FileSystem, "T": lambda: not TYPE_CHECKING and T, "Eff": lambda: not TYPE_CHECKING and Eff})  #185 (line in Coconut source)
    async def logged(op: FileSystem[T.Any]) -> Eff[T.Any]:  #185 (line in Coconut source)
        await liftIO(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [op,]}, 2, ()))))  #186 (line in Coconut source)
        return send(op)  #187 (line in Coconut source)


    assert (  #189 (line in Coconut source)
        (unIO)(  #195 (line in Coconut source)
        (runEff)(  #194 (line in Coconut source)
        (runErrorNoCallStack)(  #193 (line in Coconut source)
        (runFileSystemPure)({"a": "hi"},  #192 (line in Coconut source)
        (interpose_)(FileSystem, logged,  #191 (line in Coconut source)
        shout("a"))))))  #190 (line in Coconut source)
        ) == Right(2)  #196 (line in Coconut source)
    assert unIO(readIORef(log)) == [ReadFile("a"), WriteFile("a", "HI"), ReadFile("a")]  #197 (line in Coconut source)

    @_coconut_tco  #199 (line in Coconut source)
    def counted(op: FileSystem[T.Any]) -> Eff[T.Any]:  #199 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e))(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), send(op))  #199 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted, None, lambda: {"FileSystem": lambda: FileSystem, "T": lambda: T, "Eff": lambda: Eff})  #199 (line in Coconut source)


    assert (  #200 (line in Coconut source)
        (runPureEff)(  #205 (line in Coconut source)
        (runErrorNoCallStack)(  #204 (line in Coconut source)
        (runFileSystemPure)({"a": "hi"},  #203 (line in Coconut source)
        (impose_)(_coconut_partial(runState, 0), FileSystem, counted,  #202 (line in Coconut source)
        shout("a")))))  #201 (line in Coconut source)
        ) == Right((2, 3))  #206 (line in Coconut source)


# An effect whose operations have actions inside them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interpose)  #181 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #212 (line in Coconut source)
class Profiling(Effect[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #212 (line in Coconut source)
    """Timing things."""  #213 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #216 (line in Coconut source)
if TYPE_CHECKING:  #216 (line in Coconut source)
    class _coconut_data_fields_Profile(_coconut.typing.Tuple['str', 'Action[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #216 (line in Coconut source)
        __match_args__ = ('label', 'action')  #216 (line in Coconut source)
        def __new__(cls, label: 'str', action: 'Action[_coconut_typevar_A_2]'):  #216 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #216 (line in Coconut source)
        @_coconut.property  #216 (line in Coconut source)
        def label(self) -> 'str':  #216 (line in Coconut source)
            raise _coconut.NotImplementedError()  #216 (line in Coconut source)
        @_coconut.property  #216 (line in Coconut source)
        def action(self) -> 'Action[_coconut_typevar_A_2]':  #216 (line in Coconut source)
            raise _coconut.NotImplementedError()  #216 (line in Coconut source)
else:  #216 (line in Coconut source)
    class _coconut_data_fields_Profile(_coconut.NamedTuple("Profile", [("label", 'str'), ("action", 'Action[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #216 (line in Coconut source)
        __slots__ = ()  #216 (line in Coconut source)
class Profile(_coconut_data_fields_Profile[_coconut_typevar_A_2], Profiling[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #216 (line in Coconut source)
    __slots__ = ()  #216 (line in Coconut source)
    _coconut_is_data = True  #216 (line in Coconut source)
    __match_args__ = ('label', 'action')  #216 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #216 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #216 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #216 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #216 (line in Coconut source)
    def __eq__(self, other):  #216 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #216 (line in Coconut source)
    def __hash__(self):  #216 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #216 (line in Coconut source)
    if not TYPE_CHECKING:  #216 (line in Coconut source)
        label: str  #216 (line in Coconut source)
        action: Action[_coconut_typevar_A_2]  #216 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #216 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #216 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #216 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #216 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #216 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #216 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, action,) = _coconut.data_field_getters(2)  #216 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #216 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #216 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #216 (line in Coconut source)
        __iter_getitem__ = None  #216 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'action'))  #216 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def runProfiling(m: Action[T.Any]) -> Eff[T.Any]:  #219 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(  #219 (line in Coconut source)
        Profiling,  #220 (line in Coconut source)
        lambda env, op: localSeqUnlift(env, lambda unlift: ((_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e)(  #221 (line in Coconut source)
            modify(_coconut_complex_partial(_coconut.operator.add, {1: [f"start {op.label}",]}, 2, ())),  #222 (line in Coconut source)
            unlift(op.action)),  #223 (line in Coconut source)
            (lambda x: (_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: [f"end {op.label}",]}, 2, ())), pure(x)))))),  #224 (line in Coconut source)
        m)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProfiling)  #219 (line in Coconut source)


def test_higher_order() -> None:  #230 (line in Coconut source)
    # the action inside uses the state from where it was sent, and the handler the one outside
    program = Profile("outer", (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Profile("inner", modify(_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))), get))  #232 (line in Coconut source)
    assert ((runPureEff)((runState)([], (runProfiling)((evalState)(1, program))))) == (  #233 (line in Coconut source)
        20, ["start outer", "start inner", "end inner", "end outer"])  #234 (line in Coconut source)
    ignored = (interpret)(  #236 (line in Coconut source)
        Profiling, lambda env, op: localSeqUnlift(env, lambda unlift: unlift(op.action)),  #237 (line in Coconut source)
        Profile("a", ReadFile("x")))  #236 (line in Coconut source)
    assert (  #239 (line in Coconut source)
        ((runPureEff)((runErrorNoCallStack)((runFileSystemPure)({"x": "y"}, ignored))))  #240 (line in Coconut source)
        == Right("y"))  #241 (line in Coconut source)

    in_io = (interpret)(  #244 (line in Coconut source)
        Profiling, lambda env, op: localSeqUnliftIO(env, lambda run: run(op.action)),  #245 (line in Coconut source)
        Profile("a", (_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), get)))  #244 (line in Coconut source)
    assert unIO(runEff(evalState(1, in_io))) == 2  #247 (line in Coconut source)

    renamed = (  #249 (line in Coconut source)
        (interpose)(  #252 (line in Coconut source)
            Profiling,  #253 (line in Coconut source)
            lambda env, op: passthrough(env, Profile(op.label.upper(), op.action)),  #254 (line in Coconut source)
        (evalState)(1, program)))  #251 (line in Coconut source)
    assert ((runPureEff)((execState)([], (runProfiling)(renamed)))) == [  #257 (line in Coconut source)
        "start OUTER", "start INNER", "end INNER", "end OUTER"]  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_higher_order)  #230 (line in Coconut source)


def test_lend() -> None:  #262 (line in Coconut source)
    lending = (interpret)(  #263 (line in Coconut source)
        Profiling,  #264 (line in Coconut source)
        lambda env, op: runReader(  #265 (line in Coconut source)
            5,  #266 (line in Coconut source)
            localSeqLend(  #267 (line in Coconut source)
                [Reader,],  #268 (line in Coconut source)
                env,  #269 (line in Coconut source)
                lambda lend: localSeqUnlift(env, lambda unlift: unlift(lend(op.action))))),  #270 (line in Coconut source)
        Profile("a", ask))  #263 (line in Coconut source)
    assert runPureEff(lending) == 5  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lend)  #262 (line in Coconut source)


def test_state() -> None:  #277 (line in Coconut source)
    @do  #278 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Eff": lambda: not TYPE_CHECKING and Eff, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int})  #279 (line in Coconut source)
    async def program() -> Eff[(_coconut.typing.Tuple[int, int])]:  #279 (line in Coconut source)
        x = await get  #280 (line in Coconut source)
        await put(x + 1)  #281 (line in Coconut source)
        y = await state(lambda s: (s * 2, s + 1))  #282 (line in Coconut source)
        await modifyM(lambda s: pure(s + y))  #283 (line in Coconut source)
        z = await stateM(lambda s: pure((-s, s)))  #284 (line in Coconut source)
        return pure((y, z))  #285 (line in Coconut source)


    assert runPureEff(runState(1, program())) == ((4, -7), 7)  #287 (line in Coconut source)
    assert runPureEff(execState(0, replicateM_(20000, modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))) == 20000  #288 (line in Coconut source)
    assert (  #289 (line in Coconut source)
        runPureEff(evalState(0, (_coconut_op_U3e_U3e_U3e)(forM_(range(5000), lambda i: modify(_coconut_complex_partial(_coconut.operator.add, {1: i}, 2, ()))), gets(str))))  #290 (line in Coconut source)
        == str(sum(range(5000))))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_state)  #277 (line in Coconut source)


def test_reader_writer() -> None:  #295 (line in Coconut source)
    assert runPureEff(runReader(1, liftA2_(ask, local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), asks((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))))) == (1, 20)  #296 (line in Coconut source)
    assert runPureEff(runWriter((_coconut_op_U3e_U3e_U3e)(tell("a"), listen((_coconut_op_U3e_U3e_U3e)(tell("b"), pure(1)))))) == (  #297 (line in Coconut source)
        (1, "b"), "ab")  #298 (line in Coconut source)
    assert runPureEff(runWriter(listens(len, tell("abc")))) == (((), 3), "abc")  #300 (line in Coconut source)
    assert runPureEff(execWriter(mapM_(tell, ["x", "y"]))) == "xy"  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reader_writer)  #295 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def liftA2_(a: Eff[T.Any], b: Eff[T.Any]) -> Eff[T.Any]:  #304 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(a,  #304 (line in Coconut source)
        (lambda x: fmap(lambda y: (x, y), b)))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2_)  #304 (line in Coconut source)


def test_error() -> None:  #309 (line in Coconut source)
    # the state is kept when an error is caught
    caught = (catchError)(((_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: " there!"}, 2, ())), throwError("oops")))  #311 (line in Coconut source)
        , lambda _stack, _e: pure(()))  #312 (line in Coconut source)
    expected = ((), "Hi there!")  #314 (line in Coconut source)
    assert ((runPureEff)((runState)("Hi", (runErrorNoCallStack)(caught)))) == (  #315 (line in Coconut source)
        Right(()), expected[1])  #316 (line in Coconut source)
    assert ((runPureEff)((runErrorNoCallStack)((runState)("Hi", caught)))) == Right(  #318 (line in Coconut source)
        expected)  #319 (line in Coconut source)

    _coconut_case_match_to_0 = ((runPureEff)((runError)(throwError("oops"))))  #322 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #323 (line in Coconut source)
    if TYPE_CHECKING:  #323 (line in Coconut source)
        _coconut_match_set_name_stack = _coconut.unmatched  #323 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut.unmatched  #323 (line in Coconut source)
        stack = _coconut.unmatched  #323 (line in Coconut source)
        problem = _coconut.unmatched  #323 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #323 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #323 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #323 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #323 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_temp_5[0]  #323 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_5[1]  #323 (line in Coconut source)
                _coconut_case_match_check_0 = True  #323 (line in Coconut source)
    if _coconut_case_match_check_0:  #323 (line in Coconut source)
        stack = _coconut_match_set_name_stack  #323 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #323 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #323 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((stack, problem))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #323 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #323 (line in Coconut source)
        (name, place) = getCallStack(stack)[0]  #324 (line in Coconut source)
        assert problem == "oops", TYPE_CHECKING or _coconut_assert_msg('problem == "oops"', 'problem', problem)  #325 (line in Coconut source)
        assert place.srcLocFile.endswith("test_effectful.coco")  #326 (line in Coconut source)
    else:  #327 (line in Coconut source)
        assert False  #328 (line in Coconut source)
    assert (  #329 (line in Coconut source)
        runPureEff(  #330 (line in Coconut source)
            runErrorWith(  #331 (line in Coconut source)
                lambda _, e: pure(e), (catchError)(throwError("oops"), rethrowError)))  #332 (line in Coconut source)
        == "oops")  #335 (line in Coconut source)
    assert (  #337 (line in Coconut source)
        runPureEff(runErrorNoCallStack((fmap)(isLeft, (tryError)(throwError(1)))))  #338 (line in Coconut source)
        == Right(True))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_error)  #309 (line in Coconut source)


def test_error_types() -> None:  #343 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    def nested(problem: T.Any) -> T.Any:  #344 (line in Coconut source)
        return _coconut_tail_call_of((runPureEff))(  #348 (line in Coconut source)
            (runErrorNoCallStack)(  #347 (line in Coconut source)
            (runErrorNoCallStack)(  #346 (line in Coconut source)
            throwError(problem)  #345 (line in Coconut source)
            , str)  #346 (line in Coconut source)
            , int))  #347 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested, None, lambda: {"T": lambda: T})  #344 (line in Coconut source)


    assert nested("a") == Right(Left("a"))  #351 (line in Coconut source)
    assert nested(1) == Left(1)  #352 (line in Coconut source)
    with pytest.raises(Exception, match="no handler for this Error"):  #353 (line in Coconut source)
        nested(1.5)  #354 (line in Coconut source)
    skipping = (  #355 (line in Coconut source)
        (runErrorNoCallStack)(  #359 (line in Coconut source)
        (runErrorNoCallStack)(  #358 (line in Coconut source)
        (catchError)(  #357 (line in Coconut source)
        throwError(1)  #356 (line in Coconut source)
        , lambda _stack, _e: pure("no"), str)  #357 (line in Coconut source)
        , str)  #358 (line in Coconut source)
        , int))  #359 (line in Coconut source)
    assert runPureEff(skipping) == Left(1)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_error_types)  #343 (line in Coconut source)


def test_exceptions() -> None:  #364 (line in Coconut source)
    boom: Action[T.Any] = throwM(ValueError("boom"))  #365 (line in Coconut source)
    @_coconut_tco  #366 (line in Coconut source)
    def _coconut_lambda_1(exc: ValueError):  #366 (line in Coconut source)
        return _coconut_tail_call_of(pure)(str(exc))  #366 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"ValueError": lambda: ValueError})  #366 (line in Coconut source)

    # an error unwinds through finalizers, as an exception does

    assert unIO(runEff(catch(boom, _coconut_lambda_1))) == "boom"  #366 (line in Coconut source)

    finalized = (  #368 (line in Coconut source)
        (runState)(0,  #371 (line in Coconut source)
        (runErrorNoCallStack)(  #370 (line in Coconut source)
        finally_(throwError("oops"), modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))))  #369 (line in Coconut source)
    assert unIO(runEff(finalized)) == (Left("oops"), 1)  #373 (line in Coconut source)
    order = (  #374 (line in Coconut source)
        (execState)([],  #376 (line in Coconut source)
        bracket_(modify(_coconut_complex_partial(_coconut.operator.add, {1: ["in",]}, 2, ())), modify(_coconut_complex_partial(_coconut.operator.add, {1: ["out",]}, 2, ())), modify(_coconut_complex_partial(_coconut.operator.add, {1: ["use",]}, 2, ())))))  #375 (line in Coconut source)
    assert unIO(runEff(order)) == ["in", "use", "out"]  #378 (line in Coconut source)
    def _coconut_lambda_2(exc: ValueError):  #379 (line in Coconut source)
        return get  #379 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"ValueError": lambda: ValueError})  #379 (line in Coconut source)



    kept = (catch)((_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), boom), _coconut_lambda_2)  #379 (line in Coconut source)
    assert unIO(runEff(evalState(1, kept))) == 2  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions)  #364 (line in Coconut source)


def test_unlift() -> None:  #383 (line in Coconut source)
    @do  #384 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Eff": lambda: not TYPE_CHECKING and Eff, "int": lambda: not TYPE_CHECKING and int})  #385 (line in Coconut source)
    async def program() -> Eff[int]:  #385 (line in Coconut source)
        done = await liftIO(newEmptyMVar)  #386 (line in Coconut source)
        await withRunInIO(lambda run: forkIO(run((_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), liftIO(putMVar(done, ()))))))  #387 (line in Coconut source)
        await liftIO(takeMVar(done))  #388 (line in Coconut source)
        return get  #389 (line in Coconut source)


    assert unIO(runEff(evalState(1, program()))) == 2  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unlift)  #383 (line in Coconut source)


def test_fail() -> None:  #394 (line in Coconut source)
    assert runPureEff(runFail(pure(1))) == Right(1)  #395 (line in Coconut source)
    assert runPureEff((runState)(1, runFail((_coconut_op_U3e_U3e_U3e)(put(2), fail("no"))))) == (Left("no"), 2)  #396 (line in Coconut source)
    assert runPureEff(runFail(fail("no"))) == Left("no")  #397 (line in Coconut source)
    with pytest.raises(OSError, match="no"):  #398 (line in Coconut source)
        unIO(runEff(runFailIO(fail("no"))))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fail)  #394 (line in Coconut source)


def test_nondet() -> None:  #402 (line in Coconut source)
    program = (alt)(((_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), emptyEff)), get)  #403 (line in Coconut source)
    keep = OnEmptyKeep()  #404 (line in Coconut source)
    rollback = OnEmptyRollback()  #405 (line in Coconut source)
    assert ((runPureEff)((runState)(0, (runNonDet)(rollback, program)))) == (  #406 (line in Coconut source)
        Right(0), 0)  #407 (line in Coconut source)
    assert ((runPureEff)((runState)(0, (runNonDet)(keep, program)))) == (Right(1), 1)  #409 (line in Coconut source)
    nothing_there, left_over = ((  #410 (line in Coconut source)
        runPureEff)(  #414 (line in Coconut source)
        (runState)(0,  #413 (line in Coconut source)
        (runNonDet)(rollback, ((_coconut_op_U3e_U3e_U3e)(  #412 (line in Coconut source)
        modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), empty))))))  #411 (line in Coconut source)
    assert (isinstance)(nothing_there, Left) and left_over == 0  #416 (line in Coconut source)
    assert (  #417 (line in Coconut source)
        ((runPureEff)((runNonDet)(keep, sumEff([emptyEff, pure(2), pure(3)]))))  #418 (line in Coconut source)
        == Right(2))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nondet)  #402 (line in Coconut source)


def test_labeled() -> None:  #423 (line in Coconut source)
    @do  #424 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Eff": lambda: not TYPE_CHECKING and Eff, "Unit": lambda: not TYPE_CHECKING and Unit})  #425 (line in Coconut source)
    async def program() -> Eff[Unit]:  #425 (line in Coconut source)
        await LS.modify("a", (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #426 (line in Coconut source)
        await LS.modify("b", (_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())))  #427 (line in Coconut source)
        a = await LS.get("a")  #428 (line in Coconut source)
        return labeled("b", modify(_coconut_complex_partial(_coconut.operator.add, {1: a}, 2, ())))  #429 (line in Coconut source)


    assert (  #431 (line in Coconut source)
        ((runPureEff)((LS.runState)("b", 0, (LS.execState)("a", 1, program()))))  #432 (line in Coconut source)
        == (2, 12))  #433 (line in Coconut source)
    assert ((  #435 (line in Coconut source)
            (runPureEff)(  #439 (line in Coconut source)
            (runLabeled)("x", _coconut_lambda_partial(interpret_, FileSystem, lambda op: pure(op.path * 2)),  #438 (line in Coconut source)
            Labeled("x", ReadFile("f")))))  #437 (line in Coconut source)
        == "ff")  #441 (line in Coconut source)
    assert ((  #443 (line in Coconut source)
            (runPureEff)(  #447 (line in Coconut source)
            (LR.runReader)("r", 1,  #446 (line in Coconut source)
            LR.local("r", (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), LR.asks("r", (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))))))  #445 (line in Coconut source)
        == 20)  #449 (line in Coconut source)
    assert (  #451 (line in Coconut source)
        ((runPureEff)((LW.runWriter)("w", (_coconut_op_U3e_U3e_U3e)(LW.tell("w", "a"), LW.tell("w", "b")))))  #452 (line in Coconut source)
        == ((), "ab"))  #453 (line in Coconut source)
    # without a label, it's another effect
    with pytest.raises(Exception, match="no handler for State"):  #456 (line in Coconut source)
        runPureEff(LS.evalState("a", 1, get))  #457 (line in Coconut source)
    with pytest.raises(Exception, match="labeled 'c'"):  #458 (line in Coconut source)
        runPureEff(LS.evalState("a", 1, labeled("c", get)))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_labeled)  #423 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #462 (line in Coconut source)
class Write(Effect[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #462 (line in Coconut source)
    """Writing lines."""  #463 (line in Coconut source)


class Line(_coconut.NamedTuple("Line", [("text", 'str')]), Write[Unit]):  #466 (line in Coconut source)
    __slots__ = ()  #466 (line in Coconut source)
    _coconut_is_data = True  #466 (line in Coconut source)
    __match_args__ = ('text',)  #466 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #466 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #466 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #466 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #466 (line in Coconut source)
    def __eq__(self, other):  #466 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #466 (line in Coconut source)
    def __hash__(self):  #466 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #466 (line in Coconut source)
    if not TYPE_CHECKING:  #466 (line in Coconut source)
        text: str  #466 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #466 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #466 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #466 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #466 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #466 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #466 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #466 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #466 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #466 (line in Coconut source)
        __iter_getitem__ = None  #466 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #466 (line in Coconut source)


def test_provider() -> None:  #469 (line in Coconut source)
    @do  #470 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Eff": lambda: not TYPE_CHECKING and Eff, "Unit": lambda: not TYPE_CHECKING and Unit})  #471 (line in Coconut source)
    async def program() -> Eff[Unit]:  #471 (line in Coconut source)
        await provideWith_(Write, "in.txt", (_coconut_op_U3e_U3e_U3e)(Line("hi"), Line("there")))  #472 (line in Coconut source)
        return provideWith_(Write, "out.txt", (_coconut_op_U3e_U3e_U3e)(Line("good"), Line("bye")))  #473 (line in Coconut source)


    def runWrite(path: str) -> _coconut.typing.Callable[[Eff[T.Any]], Eff[T.Any]]:  #475 (line in Coconut source)
        return _coconut_lambda_partial(interpret_,  #476 (line in Coconut source)
            Write, lambda op: modify(_coconut_lambda_partial(insertWith, lambda new, old: old + new, path, [op.text,])))  #477 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWrite, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Eff": lambda: Eff, "T": lambda: T})  #475 (line in Coconut source)


    adjusted = (interpose)(  #480 (line in Coconut source)
        (Write, Provider),  #481 (line in Coconut source)
        lambda env, op: passthrough(env, ProvideWith(Write, "logs/" + op.input, op.action)),  #482 (line in Coconut source)
        program())  #480 (line in Coconut source)
    assert ((runPureEff)((execState)({}, (runProvider_)(Write, runWrite, program())))) == {  #484 (line in Coconut source)
        "in.txt": ["hi", "there"], "out.txt": ["good", "bye"]}  #485 (line in Coconut source)
    assert ((list)((runPureEff)((execState)({}, (runProvider_)(Write, runWrite, adjusted))))) == [  #487 (line in Coconut source)
        "logs/in.txt", "logs/out.txt"]  #488 (line in Coconut source)
    assert ((  #490 (line in Coconut source)
            (runPureEff)(  #495 (line in Coconut source)
            (execState)({},  #494 (line in Coconut source)
            (runProvider_)(Write, lambda _: runWrite("p"),  #493 (line in Coconut source)
            provide_(Write, Line("x"))))))  #492 (line in Coconut source)
        == {"p": ["x",]})  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_provider)  #469 (line in Coconut source)


class Counter(Effect[T.Any]):  #501 (line in Coconut source)
    """Making unique numbers."""  #502 (line in Coconut source)


next_number: Eff[int] = stateStaticRep(Counter, lambda n: (n, n + 1))  #505 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #505 (line in Coconut source)


def test_static() -> None:  #508 (line in Coconut source)
    assert runPureEff(evalStaticRep(Counter, 5, (_coconut_op_U3e_U3e_U3e)(next_number, next_number))) == 6  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static)  #508 (line in Coconut source)


def test_monoid() -> None:  #512 (line in Coconut source)
    assert ((runPureEff)((runWriter)(mappend((_coconut_op_U3e_U3e_U3e)(tell("a"), pure("x")), pure("y"))))) == (  #513 (line in Coconut source)
        "xy", "a")  #514 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monoid)  #512 (line in Coconut source)
