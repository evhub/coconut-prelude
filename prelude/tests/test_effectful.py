#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xda02bd95

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_effectful.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Effectful, mostly from the effectful-core package's documentation."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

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
from prelude.Effectful.Provider import ProvideWith  #47 (line in Coconut source)
from prelude.Effectful.Provider import Provider  #47 (line in Coconut source)
from prelude.Effectful.Provider import provide_  #47 (line in Coconut source)
from prelude.Effectful.Provider import provideWith_  #47 (line in Coconut source)
from prelude.Effectful.Provider import runProvider_  #47 (line in Coconut source)
from prelude.Effectful.Reader.Static import Reader  #48 (line in Coconut source)
from prelude.Effectful.Reader.Static import ask  #48 (line in Coconut source)
from prelude.Effectful.Reader.Static import asks  #48 (line in Coconut source)
from prelude.Effectful.Reader.Static import local  #48 (line in Coconut source)
from prelude.Effectful.Reader.Static import runReader  #48 (line in Coconut source)
from prelude.Effectful.State.Static.Local import evalState  #49 (line in Coconut source)
from prelude.Effectful.State.Static.Local import execState  #49 (line in Coconut source)
from prelude.Effectful.State.Static.Local import get  #49 (line in Coconut source)
from prelude.Effectful.State.Static.Local import gets  #49 (line in Coconut source)
from prelude.Effectful.State.Static.Local import modify  #49 (line in Coconut source)
from prelude.Effectful.State.Static.Local import modifyM  #49 (line in Coconut source)
from prelude.Effectful.State.Static.Local import put  #49 (line in Coconut source)
from prelude.Effectful.State.Static.Local import runState  #49 (line in Coconut source)
from prelude.Effectful.State.Static.Local import state  #49 (line in Coconut source)
from prelude.Effectful.State.Static.Local import stateM  #49 (line in Coconut source)
from prelude.Effectful.Writer.Static.Local import execWriter  #61 (line in Coconut source)
from prelude.Effectful.Writer.Static.Local import listen  #61 (line in Coconut source)
from prelude.Effectful.Writer.Static.Local import listens  #61 (line in Coconut source)
from prelude.Effectful.Writer.Static.Local import runWriter  #61 (line in Coconut source)
from prelude.Effectful.Writer.Static.Local import tell  #61 (line in Coconut source)
import prelude.Effectful.Labeled.Reader as LR  #62 (line in Coconut source)
import prelude.Effectful.Labeled.State as LS  #63 (line in Coconut source)
import prelude.Effectful.Labeled.Writer as LW  #64 (line in Coconut source)


# An effect of our own:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #70 (line in Coconut source)
class FileSystem(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #70 (line in Coconut source)
    """Reading and writing files."""  #71 (line in Coconut source)


class ReadFile(_coconut.typing.NamedTuple("ReadFile", [("path", 'str')]), FileSystem[str]):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('path',)  #74 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #74 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #74 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        path: str  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #74 (line in Coconut source)


class WriteFile(_coconut.typing.NamedTuple("WriteFile", [("path", 'str'), ("contents", 'str')]), FileSystem[Unit]):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('path', 'contents')  #77 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        path: str  #77 (line in Coconut source)
        contents: str  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, contents,) = _coconut.data_field_getters(2)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'contents'))  #77 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def in_memory(op: _coconut.typing.Union[ReadFile, WriteFile]) -> Eff[T.Any]:  #80 (line in Coconut source)

        if _coconut.isinstance(op, ReadFile):  #82 (line in Coconut source)
            _coconut_case_path_0 = op.path  #82 (line in Coconut source)
            return (_coconut_op_U3e_U3e_U3e_U3d)(gets(_coconut.operator.methodcaller("get", _coconut_case_path_0)), (lambda found: (  #82 (line in Coconut source)
                throwError(f"File not found: {_coconut_case_path_0}") if found is None else pure(found))))  #83 (line in Coconut source)
        if _coconut.isinstance(op, WriteFile):  #85 (line in Coconut source)
            _coconut_case_path_1 = op.path  #85 (line in Coconut source)
            contents = op.contents  #85 (line in Coconut source)
            return modify(_coconut_partial(insert, _coconut_case_path_1, contents))  #85 (line in Coconut source)


        raise _coconut.NotImplementedError  #80 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(op: _coconut.typing.Union[ReadFile, WriteFile]) -> None:  #80 (line in Coconut source)
        if _coconut.isinstance(op, ReadFile) or _coconut.isinstance(op, WriteFile):  #80 (line in Coconut source)
            pass  #80 (line in Coconut source)
        else:  #80 (line in Coconut source)
            _coconut.match_must_be_total(op)  #80 (line in Coconut source)

else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[ReadFile, WriteFile]', "return": 'Eff[T.Any]'})  #81 (line in Coconut source)
    def in_memory(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ReadFile):  #82 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, ReadFile, 'ReadFile', 1)  #82 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_1[0]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                path = _coconut_match_set_name_path  #82 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(gets(_coconut.operator.methodcaller("get", path)), (lambda found: (  #82 (line in Coconut source)
                    throwError(f"File not found: {path}") if found is None else pure(found))))  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, WriteFile):  #85 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, WriteFile, 'WriteFile', 2)  #85 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_3[0]  #85 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_3[1]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                path = _coconut_match_set_name_path  #85 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #85 (line in Coconut source)

                return _coconut_tail_call_of(modify)(_coconut_partial(insert, path, contents))  #85 (line in Coconut source)



        if _coconut_match_check_0 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def in_memory:', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




@_coconut_tco  #88 (line in Coconut source)
def runFileSystemPure(files: T.Mapping[str, str], m: Action[T.Any]) -> Eff[T.Any]:  #88 (line in Coconut source)
    return _coconut_tail_call_of(reinterpret_)(_coconut_partial(evalState, files), FileSystem, in_memory, m)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFileSystemPure)  #88 (line in Coconut source)


@do  #92 (line in Coconut source)
async def shout(path: str) -> Eff[int]:  #93 (line in Coconut source)
    contents = await ReadFile(path)  #94 (line in Coconut source)
    await WriteFile(path, contents.upper())  #95 (line in Coconut source)
    new = await ReadFile(path)  #96 (line in Coconut source)
    return pure(len(new) if new.isupper() else 0)  #97 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(shout)  #92 (line in Coconut source)


def test_dynamic() -> None:  #100 (line in Coconut source)
    assert ((runPureEff)((runErrorNoCallStack)((runFileSystemPure)({"a": "hello"}, shout("a"))))) == Right(5)  #101 (line in Coconut source)
    assert ((runPureEff)((runErrorNoCallStack)((runFileSystemPure)({"a": "hello"}, shout("b"))))) == Left(  #102 (line in Coconut source)
        "File not found: b")  #103 (line in Coconut source)
# the handler's own State isn't the program's
    mixed = (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(shout("a"), put("mine")), ReadFile("a"))  #106 (line in Coconut source)
    assert (  #107 (line in Coconut source)
        ((runPureEff)((runErrorNoCallStack)((runState)("yours", (runFileSystemPure)({"a": "hello"}, mixed)))))  #108 (line in Coconut source)
        == Right(("HELLO", "mine")))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dynamic)  #100 (line in Coconut source)


def test_operations_are_actions() -> None:  #113 (line in Coconut source)
    lengths = (  #114 (line in Coconut source)
        (runPureEff)(  #118 (line in Coconut source)
        (runErrorNoCallStack)(  #117 (line in Coconut source)
        (runFileSystemPure)({"a": "hello"},  #116 (line in Coconut source)
        fmap(len, ReadFile("a"))))))  #115 (line in Coconut source)
    assert lengths == Right(5)  #120 (line in Coconut source)
    either_file = (interpret_)(  #121 (line in Coconut source)
        FileSystem, lambda op: pure(op.path) if op.path == "a" else empty,  #122 (line in Coconut source)
        ((alt)(ReadFile("b"), ReadFile("a"))))  #121 (line in Coconut source)
    assert ((runPureEff)((runNonDet)(OnEmptyKeep(), either_file))) == Right("a")  #124 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _coconut_lambda_0(exc: KeyError):  #125 (line in Coconut source)
        return _coconut_tail_call_of(pure)("caught")  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"KeyError": lambda: KeyError})  #125 (line in Coconut source)



    caught = (interpret_)(  #125 (line in Coconut source)
        FileSystem, lambda op: throwM(KeyError(op.path)),  #126 (line in Coconut source)
        catch(ReadFile("a"), _coconut_lambda_0))  #125 (line in Coconut source)
    assert unIO(runEff(caught)) == "caught"  #128 (line in Coconut source)
    assert unIO(runEff((interpret_)(FileSystem, lambda _: pure(""), ((_coconut_op_U3e_U3e_U3e)(ReadFile("a"), liftIO(IO(lambda: 1))))))) == 1  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_operations_are_actions)  #113 (line in Coconut source)


def test_no_handler() -> None:  #132 (line in Coconut source)
    with pytest.raises(Exception, match="no handler for FileSystem"):  #133 (line in Coconut source)
        runPureEff(ReadFile("a"))  #134 (line in Coconut source)
    with pytest.raises(Exception, match="no handler for State"):  #135 (line in Coconut source)
        runPureEff(get)  #136 (line in Coconut source)
    with pytest.raises(Exception, match="runEff"):  #137 (line in Coconut source)
        runPureEff(liftIO(IO(lambda: 1)))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_handler)  #132 (line in Coconut source)


def test_interpose() -> None:  #141 (line in Coconut source)
    log = unIO(newIORef([]))  #142 (line in Coconut source)

    @do  #144 (line in Coconut source)
    async def logged(op: FileSystem[T.Any]) -> Eff[T.Any]:  #145 (line in Coconut source)
        await liftIO(modifyIORef(log, (_coconut_complex_partial(_coconut.operator.add, {1: [op,]}, 2, ()))))  #146 (line in Coconut source)
        return send(op)  #147 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(logged, None, lambda: {"FileSystem": lambda: FileSystem, "T": lambda: T, "Eff": lambda: Eff})  #144 (line in Coconut source)


    assert (  #149 (line in Coconut source)
        (unIO)(  #155 (line in Coconut source)
        (runEff)(  #154 (line in Coconut source)
        (runErrorNoCallStack)(  #153 (line in Coconut source)
        (runFileSystemPure)({"a": "hi"},  #152 (line in Coconut source)
        (interpose_)(FileSystem, logged,  #151 (line in Coconut source)
        shout("a"))))))  #150 (line in Coconut source)
        ) == Right(2)  #156 (line in Coconut source)
    assert unIO(readIORef(log)) == [ReadFile("a"), WriteFile("a", "HI"), ReadFile("a")]  #157 (line in Coconut source)

    @_coconut_tco  #159 (line in Coconut source)
    def counted(op: FileSystem[T.Any]) -> Eff[T.Any]:  #159 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e))(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), send(op))  #159 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted, None, lambda: {"FileSystem": lambda: FileSystem, "T": lambda: T, "Eff": lambda: Eff})  #159 (line in Coconut source)


    assert (  #160 (line in Coconut source)
        (runPureEff)(  #165 (line in Coconut source)
        (runErrorNoCallStack)(  #164 (line in Coconut source)
        (runFileSystemPure)({"a": "hi"},  #163 (line in Coconut source)
        (impose_)(_coconut_partial(runState, 0), FileSystem, counted,  #162 (line in Coconut source)
        shout("a")))))  #161 (line in Coconut source)
        ) == Right((2, 3))  #166 (line in Coconut source)


# An effect whose operations have actions inside them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interpose)  #141 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #172 (line in Coconut source)
class Profiling(Effect[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #172 (line in Coconut source)
    """Timing things."""  #173 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #176 (line in Coconut source)
if TYPE_CHECKING:  #176 (line in Coconut source)
    class _coconut_data_fields_Profile(_coconut.typing.Tuple['str', 'Action[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #176 (line in Coconut source)
        __match_args__ = ('label', 'action')  #176 (line in Coconut source)
        def __new__(cls, label: 'str', action: 'Action[_coconut_typevar_A_2]'):  #176 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #176 (line in Coconut source)
        @_coconut.property  #176 (line in Coconut source)
        def label(self) -> 'str':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
        @_coconut.property  #176 (line in Coconut source)
        def action(self) -> 'Action[_coconut_typevar_A_2]':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    class _coconut_data_fields_Profile(_coconut.typing.NamedTuple("Profile", [("label", 'str'), ("action", 'Action[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #176 (line in Coconut source)
        __slots__ = ()  #176 (line in Coconut source)
class Profile(_coconut_data_fields_Profile[_coconut_typevar_A_2], Profiling[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #176 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ('label', 'action')  #176 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #176 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #176 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        label: str  #176 (line in Coconut source)
        action: Action[_coconut_typevar_A_2]  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, action,) = _coconut.data_field_getters(2)  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'action'))  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def runProfiling(m: Action[T.Any]) -> Eff[T.Any]:  #179 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(  #179 (line in Coconut source)
        Profiling,  #180 (line in Coconut source)
        lambda env, op: localSeqUnlift(env, lambda unlift: ((_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e)(  #181 (line in Coconut source)
            modify(_coconut_complex_partial(_coconut.operator.add, {1: [f"start {op.label}",]}, 2, ())), unlift(op.action)), (lambda x: (_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: [f"end {op.label}",]}, 2, ())), pure(x)))))),  #182 (line in Coconut source)
        m)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProfiling)  #179 (line in Coconut source)


def test_higher_order() -> None:  #188 (line in Coconut source)
# the action inside uses the state from where it was sent, and the handler the one outside
    program = Profile("outer", (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Profile("inner", modify(_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())))), get))  #190 (line in Coconut source)
    assert ((runPureEff)((runState)([], (runProfiling)((evalState)(1, program))))) == (  #191 (line in Coconut source)
        20, ["start outer", "start inner", "end inner", "end outer"])  #192 (line in Coconut source)
    ignored = (interpret)(  #194 (line in Coconut source)
        Profiling, lambda env, op: localSeqUnlift(env, lambda unlift: unlift(op.action)),  #195 (line in Coconut source)
        Profile("a", ReadFile("x")))  #194 (line in Coconut source)
    assert ((runPureEff)((runErrorNoCallStack)((runFileSystemPure)({"x": "y"}, ignored)))) == Right("y")  #197 (line in Coconut source)

    in_io = (interpret)(  #199 (line in Coconut source)
        Profiling, lambda env, op: localSeqUnliftIO(env, lambda run: run(op.action)),  #200 (line in Coconut source)
        Profile("a", (_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), get)))  #199 (line in Coconut source)
    assert unIO(runEff(evalState(1, in_io))) == 2  #202 (line in Coconut source)

    renamed = (  #204 (line in Coconut source)
        (interpose)(Profiling, lambda env, op: passthrough(env, Profile(op.label.upper(), op.action)),  #207 (line in Coconut source)
        (evalState)(1, program)))  #206 (line in Coconut source)
    assert ((runPureEff)((execState)([], (runProfiling)(renamed)))) == [  #209 (line in Coconut source)
        "start OUTER", "start INNER", "end INNER", "end OUTER"]  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_higher_order)  #188 (line in Coconut source)


def test_lend() -> None:  #214 (line in Coconut source)
    lending = (interpret)(  #215 (line in Coconut source)
        Profiling,  #216 (line in Coconut source)
        lambda env, op: runReader(  #217 (line in Coconut source)
            5, localSeqLend([Reader,], env, lambda lend: localSeqUnlift(env, lambda unlift: unlift(lend(op.action))))),  #218 (line in Coconut source)
        Profile("a", ask))  #215 (line in Coconut source)
    assert runPureEff(lending) == 5  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lend)  #214 (line in Coconut source)


def test_state() -> None:  #224 (line in Coconut source)
    @do  #225 (line in Coconut source)
    async def program() -> Eff[(_coconut.typing.Tuple[int, int])]:  #226 (line in Coconut source)
        x = await get  #227 (line in Coconut source)
        await put(x + 1)  #228 (line in Coconut source)
        y = await state(lambda s: (s * 2, s + 1))  #229 (line in Coconut source)
        await modifyM(lambda s: pure(s + y))  #230 (line in Coconut source)
        z = await stateM(lambda s: pure((-s, s)))  #231 (line in Coconut source)
        return pure((y, z))  #232 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"Eff": lambda: Eff, "_coconut": lambda: _coconut, "int": lambda: int})  #225 (line in Coconut source)


    assert runPureEff(runState(1, program())) == ((4, -7), 7)  #234 (line in Coconut source)
    assert runPureEff(execState(0, replicateM_(20000, modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))) == 20000  #235 (line in Coconut source)
    assert runPureEff(evalState(0, (_coconut_op_U3e_U3e_U3e)(forM_(range(5000), lambda i: modify(_coconut_complex_partial(_coconut.operator.add, {1: i}, 2, ()))), gets(str)))) == str(sum(range(5000)))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_state)  #224 (line in Coconut source)


def test_reader_writer() -> None:  #239 (line in Coconut source)
    assert runPureEff(runReader(1, liftA2_(ask, local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), asks((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))))) == (1, 20)  #240 (line in Coconut source)
    assert runPureEff(runWriter((_coconut_op_U3e_U3e_U3e)(tell("a"), listen((_coconut_op_U3e_U3e_U3e)(tell("b"), pure(1)))))) == ((1, "b"), "ab")  #241 (line in Coconut source)
    assert runPureEff(runWriter(listens(len, tell("abc")))) == (((), 3), "abc")  #242 (line in Coconut source)
    assert runPureEff(execWriter(mapM_(tell, ["x", "y"]))) == "xy"  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reader_writer)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def liftA2_(a: Eff[T.Any], b: Eff[T.Any]) -> Eff[T.Any]:  #246 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(a, (lambda x: fmap(lambda y: (x, y), b)))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2_)  #246 (line in Coconut source)


def test_error() -> None:  #249 (line in Coconut source)
# the state is kept when an error is caught
    caught = (catchError)(((_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: " there!"}, 2, ())), throwError("oops"))), lambda _stack, _e: pure(()))  #251 (line in Coconut source)
    expected = ((), "Hi there!")  #252 (line in Coconut source)
    assert ((runPureEff)((runState)("Hi", (runErrorNoCallStack)(caught)))) == (Right(()), expected[1])  #253 (line in Coconut source)
    assert ((runPureEff)((runErrorNoCallStack)((runState)("Hi", caught)))) == Right(expected)  #254 (line in Coconut source)

    _coconut_case_match_to_0 = ((runPureEff)((runError)(throwError("oops"))))  #256 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #257 (line in Coconut source)
    if TYPE_CHECKING:  #257 (line in Coconut source)
        _coconut_match_set_name_stack = _coconut_sentinel  #257 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut_sentinel  #257 (line in Coconut source)
        stack = _coconut_sentinel  #257 (line in Coconut source)
        problem = _coconut_sentinel  #257 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #257 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #257 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #257 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #257 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_temp_5[0]  #257 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_5[1]  #257 (line in Coconut source)
                _coconut_case_match_check_0 = True  #257 (line in Coconut source)
    if _coconut_case_match_check_0:  #257 (line in Coconut source)
        stack = _coconut_match_set_name_stack  #257 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #257 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #257 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((stack, problem)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #257 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #257 (line in Coconut source)
        (name, place) = getCallStack(stack)[0]  #258 (line in Coconut source)
        assert problem == "oops", _coconut_assert_msg('problem == "oops"', 'problem', problem)  #259 (line in Coconut source)
        assert place.srcLocFile.endswith("test_effectful.coco")  #260 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #261 (line in Coconut source)
        assert False  #262 (line in Coconut source)
    assert runPureEff(runErrorWith(lambda _, e: pure(e), (catchError)(throwError("oops"), rethrowError))) == "oops"  #263 (line in Coconut source)
    assert runPureEff(runErrorNoCallStack((fmap)(isLeft, (tryError)(throwError(1))))) == Right(True)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_error)  #249 (line in Coconut source)


def test_error_types() -> None:  #267 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    def nested(problem: T.Any) -> T.Any:  #268 (line in Coconut source)
        return _coconut_tail_call_of((runPureEff))(  #269 (line in Coconut source)
            (runErrorNoCallStack)(  #272 (line in Coconut source)
            (runErrorNoCallStack)(  #271 (line in Coconut source)
            throwError(problem)  #270 (line in Coconut source)
            , str)  #271 (line in Coconut source)
            , int))  #272 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested, None, lambda: {"T": lambda: T})  #268 (line in Coconut source)


    assert nested("a") == Right(Left("a"))  #276 (line in Coconut source)
    assert nested(1) == Left(1)  #277 (line in Coconut source)
    with pytest.raises(Exception, match="no handler for this Error"):  #278 (line in Coconut source)
        nested(1.5)  #279 (line in Coconut source)
    skipping = (  #280 (line in Coconut source)
        (runErrorNoCallStack)(  #284 (line in Coconut source)
        (runErrorNoCallStack)(  #283 (line in Coconut source)
        (catchError)(  #282 (line in Coconut source)
        throwError(1)  #281 (line in Coconut source)
        , lambda _stack, _e: pure("no"), str)  #282 (line in Coconut source)
        , str)  #283 (line in Coconut source)
        , int))  #284 (line in Coconut source)
    assert runPureEff(skipping) == Left(1)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_error_types)  #267 (line in Coconut source)


def test_exceptions() -> None:  #289 (line in Coconut source)
    boom: Action[T.Any] = throwM(ValueError("boom"))  #290 (line in Coconut source)
    @_coconut_tco  #291 (line in Coconut source)
    def _coconut_lambda_1(exc: ValueError):  #291 (line in Coconut source)
        return _coconut_tail_call_of(pure)(str(exc))  #291 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"ValueError": lambda: ValueError})  #291 (line in Coconut source)

# an error unwinds through finalizers, as an exception does

    assert unIO(runEff(catch(boom, _coconut_lambda_1))) == "boom"  #291 (line in Coconut source)

    finalized = (  #293 (line in Coconut source)
        (runState)(0,  #296 (line in Coconut source)
        (runErrorNoCallStack)(  #295 (line in Coconut source)
        finally_(throwError("oops"), modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))))  #294 (line in Coconut source)
    assert unIO(runEff(finalized)) == (Left("oops"), 1)  #298 (line in Coconut source)
    order = (execState)([], bracket_(modify(_coconut_complex_partial(_coconut.operator.add, {1: ["in",]}, 2, ())), modify(_coconut_complex_partial(_coconut.operator.add, {1: ["out",]}, 2, ())), modify(_coconut_complex_partial(_coconut.operator.add, {1: ["use",]}, 2, ()))))  #299 (line in Coconut source)
    assert unIO(runEff(order)) == ["in", "use", "out"]  #300 (line in Coconut source)
    def _coconut_lambda_2(exc: ValueError):  #301 (line in Coconut source)
        return get  #301 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"ValueError": lambda: ValueError})  #301 (line in Coconut source)



    kept = (catch)((_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), boom), _coconut_lambda_2)  #301 (line in Coconut source)
    assert unIO(runEff(evalState(1, kept))) == 2  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions)  #289 (line in Coconut source)


def test_unlift() -> None:  #305 (line in Coconut source)
    @do  #306 (line in Coconut source)
    async def program() -> Eff[int]:  #307 (line in Coconut source)
        done = await liftIO(newEmptyMVar)  #308 (line in Coconut source)
        await withRunInIO(lambda run: forkIO(run((_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), liftIO(putMVar(done, ()))))))  #309 (line in Coconut source)
        await liftIO(takeMVar(done))  #310 (line in Coconut source)
        return get  #311 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"Eff": lambda: Eff, "int": lambda: int})  #306 (line in Coconut source)


    assert unIO(runEff(evalState(1, program()))) == 2  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unlift)  #305 (line in Coconut source)


def test_fail() -> None:  #316 (line in Coconut source)
    assert runPureEff(runFail(pure(1))) == Right(1)  #317 (line in Coconut source)
    assert runPureEff((runState)(1, runFail((_coconut_op_U3e_U3e_U3e)(put(2), fail("no"))))) == (Left("no"), 2)  #318 (line in Coconut source)
    assert runPureEff(runFail(fail("no"))) == Left("no")  #319 (line in Coconut source)
    with pytest.raises(OSError, match="no"):  #320 (line in Coconut source)
        unIO(runEff(runFailIO(fail("no"))))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fail)  #316 (line in Coconut source)


def test_nondet() -> None:  #324 (line in Coconut source)
    program = (alt)(((_coconut_op_U3e_U3e_U3e)(modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), emptyEff)), get)  #325 (line in Coconut source)
    keep = OnEmptyKeep()  #326 (line in Coconut source)
    rollback = OnEmptyRollback()  #327 (line in Coconut source)
    assert ((runPureEff)((runState)(0, (runNonDet)(rollback, program)))) == (Right(0), 0)  #328 (line in Coconut source)
    assert ((runPureEff)((runState)(0, (runNonDet)(keep, program)))) == (Right(1), 1)  #329 (line in Coconut source)
    nothing_there, left_over = ((  #330 (line in Coconut source)
        runPureEff)(  #334 (line in Coconut source)
        (runState)(0,  #333 (line in Coconut source)
        (runNonDet)(rollback, ((_coconut_op_U3e_U3e_U3e)(  #332 (line in Coconut source)
        modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), empty))))))  #331 (line in Coconut source)
    assert (isinstance)(nothing_there, Left) and left_over == 0  #336 (line in Coconut source)
    assert ((runPureEff)((runNonDet)(keep, sumEff([emptyEff, pure(2), pure(3)])))) == Right(2)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nondet)  #324 (line in Coconut source)


def test_labeled() -> None:  #340 (line in Coconut source)
    @do  #341 (line in Coconut source)
    async def program() -> Eff[Unit]:  #342 (line in Coconut source)
        await LS.modify("a", (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #343 (line in Coconut source)
        await LS.modify("b", (_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())))  #344 (line in Coconut source)
        a = await LS.get("a")  #345 (line in Coconut source)
        return labeled("b", modify(_coconut_complex_partial(_coconut.operator.add, {1: a}, 2, ())))  #346 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"Eff": lambda: Eff, "Unit": lambda: Unit})  #341 (line in Coconut source)


    assert ((runPureEff)((LS.runState)("b", 0, (LS.execState)("a", 1, program())))) == (2, 12)  #348 (line in Coconut source)
    assert ((  #349 (line in Coconut source)
            (runPureEff)(  #353 (line in Coconut source)
            (runLabeled)("x", _coconut_lambda_partial(interpret_, FileSystem, lambda op: pure(op.path * 2)),  #352 (line in Coconut source)
            Labeled("x", ReadFile("f")))))  #351 (line in Coconut source)
        == "ff")  #355 (line in Coconut source)
    assert ((runPureEff)((LR.runReader)("r", 1, LR.local("r", (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), LR.asks("r", (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))))) == 20  #357 (line in Coconut source)
    assert ((runPureEff)((LW.runWriter)("w", (_coconut_op_U3e_U3e_U3e)(LW.tell("w", "a"), LW.tell("w", "b"))))) == ((), "ab")  #358 (line in Coconut source)
# without a label, it's another effect
    with pytest.raises(Exception, match="no handler for State"):  #360 (line in Coconut source)
        runPureEff(LS.evalState("a", 1, get))  #361 (line in Coconut source)
    with pytest.raises(Exception, match="labeled 'c'"):  #362 (line in Coconut source)
        runPureEff(LS.evalState("a", 1, labeled("c", get)))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_labeled)  #340 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #366 (line in Coconut source)
class Write(Effect[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #366 (line in Coconut source)
    """Writing lines."""  #367 (line in Coconut source)


class Line(_coconut.typing.NamedTuple("Line", [("text", 'str')]), Write[Unit]):  #370 (line in Coconut source)
    __slots__ = ()  #370 (line in Coconut source)
    _coconut_is_data = True  #370 (line in Coconut source)
    __match_args__ = ('text',)  #370 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #370 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #370 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #370 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #370 (line in Coconut source)
    def __eq__(self, other):  #370 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #370 (line in Coconut source)
    def __hash__(self):  #370 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #370 (line in Coconut source)
    if not TYPE_CHECKING:  #370 (line in Coconut source)
        text: str  #370 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #370 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #370 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #370 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #370 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #370 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #370 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #370 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #370 (line in Coconut source)


def test_provider() -> None:  #373 (line in Coconut source)
    @do  #374 (line in Coconut source)
    async def program() -> Eff[Unit]:  #375 (line in Coconut source)
        await provideWith_(Write, "in.txt", (_coconut_op_U3e_U3e_U3e)(Line("hi"), Line("there")))  #376 (line in Coconut source)
        return provideWith_(Write, "out.txt", (_coconut_op_U3e_U3e_U3e)(Line("good"), Line("bye")))  #377 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"Eff": lambda: Eff, "Unit": lambda: Unit})  #374 (line in Coconut source)


    def runWrite(path: str) -> _coconut.typing.Callable[[Eff[T.Any]], Eff[T.Any]]:  #379 (line in Coconut source)
        return _coconut_lambda_partial(interpret_, Write, lambda op: modify(_coconut_lambda_partial(insertWith, lambda new, old: old + new, path, [op.text,])))  #380 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWrite, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Eff": lambda: Eff, "T": lambda: T})  #379 (line in Coconut source)


    adjusted = (interpose)(  #382 (line in Coconut source)
        (Write, Provider), lambda env, op: passthrough(env, ProvideWith(Write, "logs/" + op.input, op.action)),  #383 (line in Coconut source)
        program())  #382 (line in Coconut source)
    assert ((runPureEff)((execState)({}, (runProvider_)(Write, runWrite, program())))) == {  #385 (line in Coconut source)
        "in.txt": ["hi", "there"], "out.txt": ["good", "bye"]}  #386 (line in Coconut source)
    assert ((list)((runPureEff)((execState)({}, (runProvider_)(Write, runWrite, adjusted))))) == [  #388 (line in Coconut source)
        "logs/in.txt", "logs/out.txt"]  #389 (line in Coconut source)
    assert (  #391 (line in Coconut source)
        ((runPureEff)((execState)({}, (runProvider_)(Write, lambda _: runWrite("p"), provide_(Write, Line("x"))))))  #392 (line in Coconut source)
        == {"p": ["x",]})  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_provider)  #373 (line in Coconut source)


class Counter(Effect[T.Any]):  #397 (line in Coconut source)
    """Making unique numbers."""  #398 (line in Coconut source)


next_number: Eff[int] = stateStaticRep(Counter, lambda n: (n, n + 1))  #401 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #401 (line in Coconut source)


def test_static() -> None:  #404 (line in Coconut source)
    assert runPureEff(evalStaticRep(Counter, 5, (_coconut_op_U3e_U3e_U3e)(next_number, next_number))) == 6  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static)  #404 (line in Coconut source)


def test_monoid() -> None:  #408 (line in Coconut source)
    assert ((runPureEff)((runWriter)(mappend((_coconut_op_U3e_U3e_U3e)(tell("a"), pure("x")), pure("y"))))) == ("xy", "a")  #409 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monoid)  #408 (line in Coconut source)
