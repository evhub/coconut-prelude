#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd7f1234e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_polysemy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Polysemy, many of which are the polysemy package's own.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #15 (line in Coconut source)
from prelude.Control.Monad import forM_  #16 (line in Coconut source)
from prelude.Control.Monad import replicateM  #16 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #16 (line in Coconut source)
from prelude.Control.Exception import throwIO  #17 (line in Coconut source)
from prelude.Control.Monad.Fix import mfix  #18 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #19 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #19 (line in Coconut source)
from prelude.Data.IORef import newIORef  #20 (line in Coconut source)
from prelude.Data.IORef import readIORef  #20 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #20 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Polysemy")  # NOQA (all of it is tested)  #21 (line in Coconut source)
from prelude.Polysemy import *  # NOQA (all of it is tested)  #21 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #21 (line in Coconut source)
from prelude.Polysemy.Async import async_  #22 (line in Coconut source)
from prelude.Polysemy.Async import asyncToIOFinal  #22 (line in Coconut source)
from prelude.Polysemy.Async import await_  #22 (line in Coconut source)
from prelude.Polysemy.Async import cancel  #22 (line in Coconut source)
from prelude.Polysemy.Async import sequenceConcurrently  #22 (line in Coconut source)
from prelude.Polysemy.AtomicState import atomicGet  #29 (line in Coconut source)
from prelude.Polysemy.AtomicState import atomicGets  #29 (line in Coconut source)
from prelude.Polysemy.AtomicState import atomicModify  #29 (line in Coconut source)
from prelude.Polysemy.AtomicState import atomicPut  #29 (line in Coconut source)
from prelude.Polysemy.AtomicState import atomicState  #29 (line in Coconut source)
from prelude.Polysemy.AtomicState import atomicStateToIO  #29 (line in Coconut source)
from prelude.Polysemy.AtomicState import evalAtomicStateViaState  #29 (line in Coconut source)
from prelude.Polysemy.AtomicState import execAtomicStateViaState  #29 (line in Coconut source)
from prelude.Polysemy.AtomicState import runAtomicStateTVar  #29 (line in Coconut source)
from prelude.Polysemy.AtomicState import runAtomicStateViaState  #29 (line in Coconut source)
from prelude.Polysemy.Bundle import runBundle  #41 (line in Coconut source)
from prelude.Polysemy.Bundle import sendBundle  #41 (line in Coconut source)
from prelude.Polysemy.Bundle import subsumeBundle  #41 (line in Coconut source)
from prelude.Polysemy.Embed import runEmbedded  #42 (line in Coconut source)
from prelude.Polysemy.Error import Error  #43 (line in Coconut source)
from prelude.Polysemy.Error import catch  #43 (line in Coconut source)
from prelude.Polysemy.Error import catchJust  #43 (line in Coconut source)
from prelude.Polysemy.Error import errorToIOFinal  #43 (line in Coconut source)
from prelude.Polysemy.Error import fromEither  #43 (line in Coconut source)
from prelude.Polysemy.Error import fromEitherM  #43 (line in Coconut source)
from prelude.Polysemy.Error import fromException  #43 (line in Coconut source)
from prelude.Polysemy.Error import fromExceptionSem  #43 (line in Coconut source)
from prelude.Polysemy.Error import fromExceptionVia  #43 (line in Coconut source)
from prelude.Polysemy.Error import mapError  #43 (line in Coconut source)
from prelude.Polysemy.Error import note  #43 (line in Coconut source)
from prelude.Polysemy.Error import runError  #43 (line in Coconut source)
from prelude.Polysemy.Error import throw  #43 (line in Coconut source)
from prelude.Polysemy.Error import tryJust  #43 (line in Coconut source)
from prelude.Polysemy.Error import try_  #43 (line in Coconut source)
from prelude.Polysemy.Fail import failToError  #60 (line in Coconut source)
from prelude.Polysemy.Fail import failToNonDet  #60 (line in Coconut source)
from prelude.Polysemy.Fail import runFail  #60 (line in Coconut source)
from prelude.Polysemy.Final import finalToFinal  #61 (line in Coconut source)
from prelude.Polysemy.Fixpoint import fixpointToFinal  #62 (line in Coconut source)
from prelude.Polysemy.Input import Input  #63 (line in Coconut source)
from prelude.Polysemy.Input import input  #63 (line in Coconut source)
from prelude.Polysemy.Input import inputs  #63 (line in Coconut source)
from prelude.Polysemy.Input import runInputConst  #63 (line in Coconut source)
from prelude.Polysemy.Input import runInputList  #63 (line in Coconut source)
from prelude.Polysemy.Input import runInputSem  #63 (line in Coconut source)
from prelude.Polysemy.NonDet import nonDetToError  #71 (line in Coconut source)
from prelude.Polysemy.NonDet import runNonDet  #71 (line in Coconut source)
from prelude.Polysemy.NonDet import runNonDetMaybe  #71 (line in Coconut source)
from prelude.Polysemy.Opaque import fromOpaque  #72 (line in Coconut source)
from prelude.Polysemy.Opaque import toOpaque  #72 (line in Coconut source)
from prelude.Polysemy.Output import Output  #73 (line in Coconut source)
from prelude.Polysemy.Output import ignoreOutput  #73 (line in Coconut source)
from prelude.Polysemy.Output import output  #73 (line in Coconut source)
from prelude.Polysemy.Output import outputToIOMonoid  #73 (line in Coconut source)
from prelude.Polysemy.Output import outputToIOMonoidAssocR  #73 (line in Coconut source)
from prelude.Polysemy.Output import runOutputBatched  #73 (line in Coconut source)
from prelude.Polysemy.Output import runOutputList  #73 (line in Coconut source)
from prelude.Polysemy.Output import runOutputMonoid  #73 (line in Coconut source)
from prelude.Polysemy.Output import runOutputMonoidAssocR  #73 (line in Coconut source)
from prelude.Polysemy.Output import runOutputMonoidIORef  #73 (line in Coconut source)
from prelude.Polysemy.Output import runOutputMonoidTVar  #73 (line in Coconut source)
from prelude.Polysemy.Output import runOutputSem  #73 (line in Coconut source)
from prelude.Polysemy.Reader import Ask  #87 (line in Coconut source)
from prelude.Polysemy.Reader import Local  #87 (line in Coconut source)
from prelude.Polysemy.Reader import Reader  #87 (line in Coconut source)
from prelude.Polysemy.Reader import ask  #87 (line in Coconut source)
from prelude.Polysemy.Reader import asks  #87 (line in Coconut source)
from prelude.Polysemy.Reader import inputToReader  #87 (line in Coconut source)
from prelude.Polysemy.Reader import local  #87 (line in Coconut source)
from prelude.Polysemy.Reader import runReader  #87 (line in Coconut source)
from prelude.Polysemy.Resource import bracket  #97 (line in Coconut source)
from prelude.Polysemy.Resource import bracketOnError  #97 (line in Coconut source)
from prelude.Polysemy.Resource import bracket_  #97 (line in Coconut source)
from prelude.Polysemy.Resource import finally_  #97 (line in Coconut source)
from prelude.Polysemy.Resource import onException  #97 (line in Coconut source)
from prelude.Polysemy.Resource import resourceToIOFinal  #97 (line in Coconut source)
from prelude.Polysemy.Resource import runResource  #97 (line in Coconut source)
from prelude.Polysemy.Scoped import interpretScoped  #106 (line in Coconut source)
from prelude.Polysemy.Scoped import interpretScopedAs  #106 (line in Coconut source)
from prelude.Polysemy.Scoped import interpretScopedH  #106 (line in Coconut source)
from prelude.Polysemy.Scoped import interpretScopedH_  #106 (line in Coconut source)
from prelude.Polysemy.Scoped import interpretScopedWith  #106 (line in Coconut source)
from prelude.Polysemy.Scoped import interpretScopedWithH  #106 (line in Coconut source)
from prelude.Polysemy.Scoped import rescope  #106 (line in Coconut source)
from prelude.Polysemy.Scoped import runScoped  #106 (line in Coconut source)
from prelude.Polysemy.Scoped import scoped  #106 (line in Coconut source)
from prelude.Polysemy.Scoped import scoped_  #106 (line in Coconut source)
from prelude.Polysemy.State import State  #118 (line in Coconut source)
from prelude.Polysemy.State import evalState  #118 (line in Coconut source)
from prelude.Polysemy.State import execState  #118 (line in Coconut source)
from prelude.Polysemy.State import get  #118 (line in Coconut source)
from prelude.Polysemy.State import gets  #118 (line in Coconut source)
from prelude.Polysemy.State import modify  #118 (line in Coconut source)
from prelude.Polysemy.State import put  #118 (line in Coconut source)
from prelude.Polysemy.State import runState  #118 (line in Coconut source)
from prelude.Polysemy.State import runStateIORef  #118 (line in Coconut source)
from prelude.Polysemy.State import stateToIO  #118 (line in Coconut source)
from prelude.Polysemy.Tagged import retag  #130 (line in Coconut source)
from prelude.Polysemy.Tagged import tag  #130 (line in Coconut source)
from prelude.Polysemy.Tagged import tagged  #130 (line in Coconut source)
from prelude.Polysemy.Tagged import untag  #130 (line in Coconut source)
from prelude.Polysemy.Trace import Trace  #131 (line in Coconut source)
from prelude.Polysemy.Trace import ignoreTrace  #131 (line in Coconut source)
from prelude.Polysemy.Trace import outputToTrace  #131 (line in Coconut source)
from prelude.Polysemy.Trace import runTraceList  #131 (line in Coconut source)
from prelude.Polysemy.Trace import trace  #131 (line in Coconut source)
from prelude.Polysemy.Trace import traceToIO  #131 (line in Coconut source)
from prelude.Polysemy.Trace import traceToOutput  #131 (line in Coconut source)
from prelude.Polysemy.Writer import censor  #140 (line in Coconut source)
from prelude.Polysemy.Writer import listen  #140 (line in Coconut source)
from prelude.Polysemy.Writer import outputToWriter  #140 (line in Coconut source)
from prelude.Polysemy.Writer import pass_  #140 (line in Coconut source)
from prelude.Polysemy.Writer import runWriter  #140 (line in Coconut source)
from prelude.Polysemy.Writer import runWriterAssocR  #140 (line in Coconut source)
from prelude.Polysemy.Writer import runWriterTVar  #140 (line in Coconut source)
from prelude.Polysemy.Writer import tell  #140 (line in Coconut source)
from prelude.Polysemy.Writer import writerToIOAssocRFinal  #140 (line in Coconut source)
from prelude.Polysemy.Writer import writerToIOFinal  #140 (line in Coconut source)
from prelude.tests.helpers import raised  #152 (line in Coconut source)

unit: Sem[Unit] = Sem.__pure__(())  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)


# An effect of one's own:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #160 (line in Coconut source)
class Teletype(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #160 (line in Coconut source)
    """Talking to someone."""  #161 (line in Coconut source)


class ReadTTY(_coconut.collections.namedtuple("ReadTTY", ()), Teletype[str]):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ()  #164 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #164 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #164 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #164 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #164 (line in Coconut source)
        __iter_getitem__ = None  #164 (line in Coconut source)

class WriteTTY(_coconut.NamedTuple("WriteTTY", [("line", 'str')]), Teletype[Unit]):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('line',)  #165 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #165 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #165 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        line: str  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line,) = _coconut.data_field_getters(1)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #165 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #165 (line in Coconut source)
        __iter_getitem__ = None  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line',))  #165 (line in Coconut source)


@do  #168 (line in Coconut source)
@_coconut_lazy_annotated  #169 (line in Coconut source)
async def echo() -> Sem[Unit]:  #169 (line in Coconut source)
    line = await ReadTTY()  #170 (line in Coconut source)
    return unit if line == "" else WriteTTY(line).__bind__(lambda _: echo())  #171 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def pretending(lines: _coconut.typing.Sequence[str], m: Action[_coconut_typevar_A_1]) -> Sem[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut_typevar_A_1])]:  #174 (line in Coconut source)
    if TYPE_CHECKING:  #178 (line in Coconut source)
        @_coconut_tco  #178 (line in Coconut source)
        def _coconut_where_handler_0(op: _coconut.typing.Union[ReadTTY, WriteTTY]) -> Sem[T.Any]:  #178 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #178 (line in Coconut source)
                if _coconut.isinstance(op, ReadTTY) or _coconut.isinstance(op, WriteTTY):  #178 (line in Coconut source)
                    pass  #178 (line in Coconut source)
                else:  #178 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #178 (line in Coconut source)
            if _coconut.isinstance(op, ReadTTY):  #180 (line in Coconut source)
                return input.__fmap__(_coconut_partial(maybe, "", ident))  #180 (line in Coconut source)
            if _coconut.isinstance(op, WriteTTY):  #181 (line in Coconut source)
                line = op.line  #181 (line in Coconut source)
                return output(line)  #181 (line in Coconut source)


            raise _coconut.NotImplementedError  #178 (line in Coconut source)
    else:  #178 (line in Coconut source)
        @_coconut_tco  #178 (line in Coconut source)
        @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[ReadTTY, WriteTTY]', "return": 'Sem[T.Any]'}, closure={"_coconut": lambda: _coconut, "ReadTTY": lambda: ReadTTY, "WriteTTY": lambda: WriteTTY, "Sem": lambda: Sem, "T": lambda: T})  #178 (line in Coconut source)
        def _coconut_where_handler_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #178 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
            if not _coconut_match_check_0:  #180 (line in Coconut source)
                if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #180 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ReadTTY if TYPE_CHECKING or _coconut_type(ReadTTY) is _coconut_type else _coconut_checkable(ReadTTY)):  #180 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, ReadTTY, 'ReadTTY', 0)  #180 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_0 = True  #180 (line in Coconut source)
                if _coconut_match_check_0:  #180 (line in Coconut source)

                    return _coconut_tail_call_of(input.__fmap__)(_coconut_partial(maybe, "", ident))  #180 (line in Coconut source)

            if not _coconut_match_check_0:  #181 (line in Coconut source)
                if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #181 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, WriteTTY if TYPE_CHECKING or _coconut_type(WriteTTY) is _coconut_type else _coconut_checkable(WriteTTY)):  #181 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, WriteTTY, 'WriteTTY', 1)  #181 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #181 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_match_temp_3[0]  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_0 = True  #181 (line in Coconut source)
                if _coconut_match_check_0:  #181 (line in Coconut source)
                    line = _coconut_match_set_name_line  #181 (line in Coconut source)

                    return _coconut_tail_call_of(output)(line)  #181 (line in Coconut source)



            if _coconut_match_check_0 is False:  #178 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handler', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)




    return _coconut_tail_call_of(runOutputList)(  #175 (line in Coconut source)
        runInputList(lines, reinterpret(Teletype, [Input, Output], _coconut_where_handler_0, m)))  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretending)  #174 (line in Coconut source)


def test_teletype():  #184 (line in Coconut source)
    assert run(pretending(["a", "b", "", "c"], echo())) == (["a", "b"], ())  #185 (line in Coconut source)
    assert "Teletype" in str(raised(_coconut_implicit_lambda(lambda _=None: run(echo()))))  #186 (line in Coconut source)
    assert "WriteTTY" not in str(raised(_coconut_implicit_lambda(lambda _=None: run(echo()))))  #187 (line in Coconut source)



def test_teletype_in_io():  #190 (line in Coconut source)
    said = unIO(newIORef([]))  #191 (line in Coconut source)

    if TYPE_CHECKING:  #193 (line in Coconut source)
        @_coconut_tco  #193 (line in Coconut source)
        def in_io(op: _coconut.typing.Union[ReadTTY, WriteTTY]) -> Sem[T.Any]:  #193 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #193 (line in Coconut source)
                if _coconut.isinstance(op, ReadTTY) or _coconut.isinstance(op, WriteTTY):  #193 (line in Coconut source)
                    pass  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #193 (line in Coconut source)
            if _coconut.isinstance(op, ReadTTY):  #195 (line in Coconut source)
                return embed(readIORef(said)).__fmap__(  #195 (line in Coconut source)
                    lambda xs: "" if len(xs) > 2 else "hi")  #196 (line in Coconut source)
            if _coconut.isinstance(op, WriteTTY):  #198 (line in Coconut source)
                line = op.line  #198 (line in Coconut source)
                return embed(readIORef(said)).__bind__(lambda xs: embed(writeIORef(said, [*xs, line])))  #199 (line in Coconut source)

            raise _coconut.NotImplementedError  #193 (line in Coconut source)
    else:  #193 (line in Coconut source)
        @_coconut_tco  #193 (line in Coconut source)
        @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[ReadTTY, WriteTTY]', "return": 'Sem[T.Any]'}, closure={"_coconut": lambda: _coconut, "ReadTTY": lambda: ReadTTY, "WriteTTY": lambda: WriteTTY, "Sem": lambda: Sem, "T": lambda: T})  #193 (line in Coconut source)
        def in_io(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #193 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
            if not _coconut_match_check_1:  #195 (line in Coconut source)
                if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #195 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, ReadTTY if TYPE_CHECKING or _coconut_type(ReadTTY) is _coconut_type else _coconut_checkable(ReadTTY)):  #195 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, ReadTTY, 'ReadTTY', 0)  #195 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #195 (line in Coconut source)
                            if not _coconut_match_kwargs:  #195 (line in Coconut source)
                                _coconut_match_check_1 = True  #195 (line in Coconut source)
                if _coconut_match_check_1:  #195 (line in Coconut source)

                    return _coconut_tail_call_of(embed(readIORef(said)).__fmap__)(  #195 (line in Coconut source)
                        lambda xs: "" if len(xs) > 2 else "hi")  #196 (line in Coconut source)

            if not _coconut_match_check_1:  #198 (line in Coconut source)
                if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #198 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, WriteTTY if TYPE_CHECKING or _coconut_type(WriteTTY) is _coconut_type else _coconut_checkable(WriteTTY)):  #198 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, WriteTTY, 'WriteTTY', 1)  #198 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #198 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_match_temp_7[0]  #198 (line in Coconut source)
                            if not _coconut_match_kwargs:  #198 (line in Coconut source)
                                _coconut_match_check_1 = True  #198 (line in Coconut source)
                if _coconut_match_check_1:  #198 (line in Coconut source)
                    line = _coconut_match_set_name_line  #198 (line in Coconut source)

                    return _coconut_tail_call_of(embed(readIORef(said)).__bind__)(lambda xs: embed(writeIORef(said, [*xs, line])))  #199 (line in Coconut source)


            if _coconut_match_check_1 is False:  #193 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def in_io', _coconut_match_args, _coconut_match_kwargs)  #193 (line in Coconut source)




    assert unIO(runM(interpret(Teletype, in_io, echo()))) == ()  #201 (line in Coconut source)
    assert unIO(readIORef(said)) == ["hi",] * 3  #202 (line in Coconut source)
    assert unIO(runM(liftIO(readIORef(said)).__fmap__(len))) == 3  #203 (line in Coconut source)



def test_many_steps():  #206 (line in Coconut source)
    counting = replicateM_(20000, modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #207 (line in Coconut source)
    assert run(execState(0, counting)) == 20000  #208 (line in Coconut source)
    assert run(runError(execState(0, runReader(1, counting)))) == Right(20000)  #209 (line in Coconut source)

    @_coconut_tco  #211 (line in Coconut source)
    def count_down() -> Sem[int]:  #211 (line in Coconut source)
        return _coconut_tail_call_of(get.__bind__)(  #212 (line in Coconut source)
            lambda n: Sem.__pure__(n) if n == 0 else put(n - 1).__bind__(lambda _: count_down()))  #213 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_down, None, lambda: {"Sem": lambda: Sem, "int": lambda: int})  #211 (line in Coconut source)


    assert run(runState(20000, count_down())) == (0, 0)  #216 (line in Coconut source)
    nested = reduce(lambda m, _: m.__bind__(lambda _: modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), range(20000), unit)  #217 (line in Coconut source)
    assert run(execState(0, nested)) == 20000  #218 (line in Coconut source)



def test_order_of_interpreters():  #221 (line in Coconut source)
    m = put(1).__bind__(lambda _: throw("no")).__bind__(lambda _: put(2))  #222 (line in Coconut source)
    assert run(runState(0, runError(m))) == (1, Left("no"))  #223 (line in Coconut source)
    assert run(runError(runState(0, m))) == Left("no")  #224 (line in Coconut source)
    caught = catch(put(1).__bind__(lambda _: throw("no")), lambda _: get)  #225 (line in Coconut source)
    assert run(runState(0, runError(caught))) == (1, Right(1))  #226 (line in Coconut source)
    assert run(runError(runState(0, caught))) == Right((0, 0))  #227 (line in Coconut source)


# State, Reader, Input, Output:



def test_state():  #233 (line in Coconut source)
    assert run(runState(3, gets(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))) == (3, 4)  #234 (line in Coconut source)
    assert run(evalState(3, modify(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())).__bind__(lambda _: get))) == 6  #235 (line in Coconut source)
    assert unIO(runM(stateToIO(3, modify(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))) == (6, ())  #236 (line in Coconut source)



@do  #239 (line in Coconut source)
@_coconut_lazy_annotated  #240 (line in Coconut source)
async def _counting() -> Sem[int]:  #240 (line in Coconut source)
    await atomicPut(5)  #241 (line in Coconut source)
    await atomicModify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))  #242 (line in Coconut source)
    old = await atomicState(lambda x: (x * 2, x))  #243 (line in Coconut source)
    new = await atomicGet  #244 (line in Coconut source)
    twice = await atomicGets(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))  #245 (line in Coconut source)
    return Sem.__pure__(old + new + twice)  #246 (line in Coconut source)



def test_atomic_state():  #249 (line in Coconut source)
    assert run(runAtomicStateViaState(0, _counting())) == (12, 42)  #250 (line in Coconut source)
    assert run(evalAtomicStateViaState(0, _counting())) == 42  #251 (line in Coconut source)
    assert run(execAtomicStateViaState(0, _counting())) == 12  #252 (line in Coconut source)
    assert unIO(runM(atomicStateToIO(0, _counting()))) == (12, 42)  #253 (line in Coconut source)
    tvar = unIO(newTVarIO(0))  #254 (line in Coconut source)
    assert unIO(runM(runAtomicStateTVar(tvar, _counting()))) == 42  #255 (line in Coconut source)
    assert unIO(readTVarIO(tvar)) == 12  #256 (line in Coconut source)
    # (a program's own State is another one)
    both = _counting().__bind__(lambda _: modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #258 (line in Coconut source)
    assert run(runState(0, runAtomicStateViaState(0, both))) == (1, (12, ()))  #259 (line in Coconut source)



def test_reader():  #262 (line in Coconut source)
    nested = local((_coconut_complex_partial(_coconut.operator.add, {1: " world"}, 2, ())), local((_coconut_complex_partial(_coconut.operator.add, {1: "!"}, 2, ())), ask))  #263 (line in Coconut source)
    assert run(runReader("hello", nested)) == "hello world!"  #264 (line in Coconut source)
    assert run(runReader("hello", asks(len))) == 5  #265 (line in Coconut source)
    assert run(runReader(1, inputToReader(inputs(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))) == 2  #266 (line in Coconut source)
    # (local goes back, and state passes through it)
    m = local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), ask.__bind__(put)).__bind__(lambda _: ask)  #268 (line in Coconut source)
    assert run(runState(0, runReader(1, m))) == (2, 1)  #269 (line in Coconut source)
    assert run(runReader(1, runState(0, m))) == (2, 1)  #270 (line in Coconut source)



def test_input():  #273 (line in Coconut source)
    three = replicateM(3, input)  #274 (line in Coconut source)
    assert run(runInputList([1, 2], three)) == [Just(1), Just(2), Nothing()]  #275 (line in Coconut source)
    assert run(runInputConst(1, three)) == [1, 1, 1]  #276 (line in Coconut source)
    counted = modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())).__bind__(lambda _: get)  #277 (line in Coconut source)
    assert run(evalState(0, runInputSem(counted, three))) == [1, 2, 3]  #278 (line in Coconut source)



def _batches(size: int) -> _coconut.typing.Sequence[_coconut.typing.Sequence[int]]:  #281 (line in Coconut source)
    return (((run)(  #285 (line in Coconut source)
        (runOutputList)(  #284 (line in Coconut source)
        (runOutputBatched)(size,  #283 (line in Coconut source)
        forM_(range(100), output)))))[0])  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_batches)  #281 (line in Coconut source)


@pytest.mark.parametrize("size", [1, *range(5, 14), 99, 100, 101])  #290 (line in Coconut source)
@_coconut_lazy_annotated  #291 (line in Coconut source)
def test_output_batched(size: int):  #291 (line in Coconut source)
    batches = _batches(size)  #292 (line in Coconut source)
    assert len(batches) == (100 + size - 1) // size  #293 (line in Coconut source)
    assert all((len(batch) == size for batch in batches[:-1]))  #294 (line in Coconut source)
    assert [x for batch in batches for x in batch] == list(range(100))  #295 (line in Coconut source)



def test_output():  #298 (line in Coconut source)
    assert _batches(0) == []  #299 (line in Coconut source)
    some: Sem[Unit] = forM_([1, 2, 3], output)  #300 (line in Coconut source)
    assert run(runOutputList(some)) == ([1, 2, 3], ())  #301 (line in Coconut source)
    assert run(runOutputMonoid(str, some)) == ("123", ())  #302 (line in Coconut source)
    assert run(runOutputMonoidAssocR(str, some)) == ("123", ())  #303 (line in Coconut source)
    assert run(ignoreOutput(some)) == ()  #304 (line in Coconut source)
    assert unIO(runM(outputToIOMonoid(str, some))) == ("123", ())  #305 (line in Coconut source)
    assert unIO(runM(outputToIOMonoidAssocR(str, some))) == ("123", ())  #306 (line in Coconut source)
    assert run(execState(0, runOutputSem(lambda x: modify(_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), some))) == 6  #307 (line in Coconut source)
    assert run(runWriter(outputToWriter(output("a").__bind__(lambda _: tell("b"))))) == (  #308 (line in Coconut source)
        "ab", ())  #309 (line in Coconut source)
    undone = catch(some.__bind__(lambda _: throw(())), lambda _: output(4))  #312 (line in Coconut source)
    assert run(runError(runOutputList(undone))) == Right(([4,], ()))  #313 (line in Coconut source)
    assert run(runOutputList(runError(undone))) == ([1, 2, 3, 4], Right(()))  #314 (line in Coconut source)



@do  #317 (line in Coconut source)
@_coconut_lazy_annotated  #318 (line in Coconut source)
async def _outputs_in_thread() -> Sem[Unit]:  #318 (line in Coconut source)
    await output(1)  #319 (line in Coconut source)
    started = await async_(output(2))  #320 (line in Coconut source)
    await await_(started)  #321 (line in Coconut source)
    return unit  #322 (line in Coconut source)



def test_output_from_threads():  #325 (line in Coconut source)
    ref = unIO(newIORef(""))  #326 (line in Coconut source)
    (  #327 (line in Coconut source)
        (unIO)(  #333 (line in Coconut source)
        (runFinal)(  #332 (line in Coconut source)
        (embedToFinal)(  #331 (line in Coconut source)
        (asyncToIOFinal)(  #330 (line in Coconut source)
        (runOutputMonoidIORef)(ref, str,  #329 (line in Coconut source)
        _outputs_in_thread()))))))  #328 (line in Coconut source)
    assert unIO(readIORef(ref)) == "12"  #335 (line in Coconut source)
    tvar = unIO(newTVarIO(""))  #336 (line in Coconut source)
    (  #337 (line in Coconut source)
        (unIO)(  #343 (line in Coconut source)
        (runFinal)(  #342 (line in Coconut source)
        (embedToFinal)(  #341 (line in Coconut source)
        (asyncToIOFinal)(  #340 (line in Coconut source)
        (runOutputMonoidTVar)(tvar, str,  #339 (line in Coconut source)
        _outputs_in_thread()))))))  #338 (line in Coconut source)
    assert unIO(readTVarIO(tvar)) == "12"  #345 (line in Coconut source)


# Trace and intercept:



def test_trace(capsys: T.Any):  #351 (line in Coconut source)
    m = trace("a").__bind__(lambda _: trace("b"))  #352 (line in Coconut source)
    assert run(runTraceList(m)) == (["a", "b"], ())  #353 (line in Coconut source)
    assert run(ignoreTrace(m)) == ()  #354 (line in Coconut source)
    assert run(runOutputList(traceToOutput(m))) == (["a", "b"], ())  #355 (line in Coconut source)
    assert run(runTraceList(outputToTrace(str, output(1)))) == (["1",], ())  #356 (line in Coconut source)
    unIO(runM(traceToIO(m)))  #357 (line in Coconut source)
    assert capsys.readouterr().out == "a\nb\n"  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trace)  #351 (line in Coconut source)


def test_intercept():  #361 (line in Coconut source)
    logged = intercept(  #362 (line in Coconut source)
        Trace,  #363 (line in Coconut source)
        lambda op: trace("logged " + op.message).__bind__(lambda _: trace(op.message)),  #364 (line in Coconut source)
        trace("outside").__bind__(  #365 (line in Coconut source)
            lambda _: bracket(unit, Sem.__pure__, lambda _: trace("inside"))))  #366 (line in Coconut source)
    assert run(runTraceList(runResource(logged))) == (  #369 (line in Coconut source)
        ["logged outside", "outside", "logged inside", "inside"], ())  #370 (line in Coconut source)



def test_interceptH():  #374 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    def shouting(op: _coconut.typing.Union[Ask, Local]) -> Sem[T.Any]:  #375 (line in Coconut source)
        _coconut_case_match_to_0 = op  #376 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #377 (line in Coconut source)
        if TYPE_CHECKING:  #377 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #377 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ask if TYPE_CHECKING or _coconut_type(Ask) is _coconut_type else _coconut_checkable(Ask)):  #377 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Ask, 'Ask', 0)  # type: _coconut_matched_fields  #377 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #377 (line in Coconut source)
                _coconut_case_match_check_0 = True  #377 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #377 (line in Coconut source)
            return _coconut_tail_call_of(liftT)(asks(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))))  #378 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #379 (line in Coconut source)
            if TYPE_CHECKING:  #379 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #379 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #379 (line in Coconut source)
                m = _coconut.unmatched  #379 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Local if TYPE_CHECKING or _coconut_type(Local) is _coconut_type else _coconut_checkable(Local)):  #379 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Local, 'Local', 2)  # type: _coconut_matched_fields  #379 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #379 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_9[1]  #379 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #379 (line in Coconut source)
            if _coconut_case_match_check_0:  #379 (line in Coconut source)
                m = _coconut_match_set_name_m  #379 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #379 (line in Coconut source)
                return _coconut_tail_call_of(runTSimple)(m)  #380 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #376 (line in Coconut source)
            if TYPE_CHECKING:  #376 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #376 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Ask, 0)[0] or Ask) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Local, 2)[0] or Local):  #376 (line in Coconut source)
                    _coconut.match_already_handled()  #376 (line in Coconut source)
                else:  #376 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #376 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #376 (line in Coconut source)
                assert not _coconut.isinstance(op, (_coconut.unhandled_data_type(Ask, 0)[0] or Ask, _coconut.unhandled_data_type(Local, 2)[0] or Local))  #376 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouting, None, lambda: {"_coconut": lambda: _coconut, "Ask": lambda: Ask, "Local": lambda: Local, "Sem": lambda: Sem, "T": lambda: T})  #375 (line in Coconut source)


    assert run(runReader("a", interceptH(Reader, shouting, local((_coconut_complex_partial(_coconut.operator.add, {1: "b"}, 2, ())), ask)))) == "A"  #382 (line in Coconut source)


# NonDet and Fail:



def test_non_det():  #388 (line in Coconut source)
    assert run(runNonDet(alt(pure("1"), Sem.__pure__("2")))) == ["1", "2"]  #389 (line in Coconut source)
    assert run(runNonDet(alt(Sem.__empty__(), Sem.__pure__("2")))) == ["2",]  #390 (line in Coconut source)
    assert run(runNonDet(alt(Sem.__pure__("1"), Sem.__empty__()))) == ["1",]  #391 (line in Coconut source)
    choice = alt(Sem.__pure__(1), Sem.__pure__(2))  #392 (line in Coconut source)
    pairs = choice.__bind__(lambda x: alt(Sem.__pure__(x * 10), Sem.__pure__(x * 100)))  #393 (line in Coconut source)
    assert run(runNonDet(pairs)) == [10, 100, 20, 200]  #394 (line in Coconut source)
    assert run(runNonDetMaybe(pairs)) == Just(10)  #395 (line in Coconut source)
    assert run(runError(nonDetToError("none", pairs))) == Right(10)  #396 (line in Coconut source)
    assert run(runError(nonDetToError("none", Sem.__empty__()))) == Left("none")  #397 (line in Coconut source)
    # (a choice that's been made isn't gone back on)
    later = choice.__bind__(lambda x: Sem.__pure__(x) if x == 2 else Sem.__empty__())  #399 (line in Coconut source)
    assert run(runNonDet(later)) == [2,]  #400 (line in Coconut source)
    assert run(runNonDetMaybe(later)) == Nothing()  #401 (line in Coconut source)



def test_non_det_maybe_and_traces():  #404 (line in Coconut source)
    first = alt(unit, trace("trace"))  #405 (line in Coconut source)
    assert run(runNonDetMaybe(runTraceList(first))) == Just(([], ()))  #406 (line in Coconut source)
    assert run(runTraceList(runNonDetMaybe(first))) == ([], Just(()))  #407 (line in Coconut source)
    second = alt(trace("sim").__bind__(lambda _: Sem.__empty__()), trace("salabim"))  #408 (line in Coconut source)
    assert run(runNonDetMaybe(runTraceList(second))) == Just((["salabim",], ()))  #409 (line in Coconut source)
    assert run(runTraceList(runNonDetMaybe(second))) == (["sim", "salabim"], Just(()))  #410 (line in Coconut source)



def test_non_det_inside_operations():  #413 (line in Coconut source)
    m = local(lambda _: (), alt(trace("1"), trace("2"))).__bind__(lambda _: trace("3"))  #414 (line in Coconut source)
    assert run(runTraceList(runReader((), runNonDet(m))))[0] == ["1", "2", "3", "3"]  #415 (line in Coconut source)
    assert run(runTraceList(runNonDet(runReader((), m))))[0] == ["1", "3", "2", "3"]  #416 (line in Coconut source)



def test_non_det_and_state():  #419 (line in Coconut source)
    m = alt(put(1), put(2)).__bind__(lambda _: modify(_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ()))).__bind__(lambda _: get)  #420 (line in Coconut source)
    assert run(runState(0, runNonDet(m))) == (12, [11, 12])  #421 (line in Coconut source)
    assert run(runNonDet(runState(0, m))) == [(11, 11), (12, 12)]  #422 (line in Coconut source)



@do  #425 (line in Coconut source)
@_coconut_lazy_annotated  #426 (line in Coconut source)
async def _matching(x: Maybe[bool]) -> Sem[bool]:  #426 (line in Coconut source)
    _coconut_match_to_0 = await Sem.__pure__(x)  #427 (line in Coconut source)
    _coconut_match_check_2 = False  #427 (line in Coconut source)
    if TYPE_CHECKING:  #427 (line in Coconut source)
        _coconut_match_set_name_b = _coconut.unmatched  #427 (line in Coconut source)
        b = _coconut.unmatched  #427 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #427 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #427 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #427 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_10[0]  #427 (line in Coconut source)
            _coconut_match_check_2 = True  #427 (line in Coconut source)
        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #427 (line in Coconut source)
            _coconut_match_check_2 = None  #427 (line in Coconut source)
            _coconut_match_left_out_0 = (_coconut_match_to_0, Just, 'Just', 1, ())  #427 (line in Coconut source)
    if _coconut_match_check_2:  #427 (line in Coconut source)
        b = _coconut_match_set_name_b  #427 (line in Coconut source)
    if not _coconut_match_check_2:  #427 (line in Coconut source)
        raise _coconut_MatchError('Just(b) = await Sem.__pure__(x)', _coconut_match_to_0, (), not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #427 (line in Coconut source)

    return Sem.__pure__(b)  #428 (line in Coconut source)



def test_fail():  #431 (line in Coconut source)
    assert run(runNonDet(failToNonDet(_matching(Nothing())))) == []  #432 (line in Coconut source)
    assert run(runNonDetMaybe(failToNonDet(_matching(Just(True))))) == Just(True)  #433 (line in Coconut source)
    assert run(runFail(_matching(Just(False)))) == Right(False)  #434 (line in Coconut source)
    assert (isinstance)(run(runFail(_matching(Nothing()))), Left)  #435 (line in Coconut source)
    assert run(runFail(Sem.__fail__("no"))) == Left("no")  #436 (line in Coconut source)
    assert run(runError(failToError(len, Sem.__fail__("no")))) == Left(2)  #437 (line in Coconut source)


# Error:



class MyExc(Exception):  #443 (line in Coconut source)
    pass  #444 (line in Coconut source)


def test_error():  #447 (line in Coconut source)
    assert run(runError(note("e", Nothing()))) == Left("e")  #448 (line in Coconut source)
    assert run(runError(note("e", Just(1)))) == Right(1)  #449 (line in Coconut source)
    assert run(runError(try_(throw(1)))) == Right(Left(1))  #450 (line in Coconut source)
    assert run(runError(try_(Sem.__pure__(1)))) == Right(Right(1))  #451 (line in Coconut source)
    odd = lambda e: Just(e // 2) if e % 2 else Nothing()  #452 (line in Coconut source)
    assert run(runError(tryJust(odd, throw(3)))) == Right(Left(1))  #453 (line in Coconut source)
    assert run(runError(tryJust(odd, throw(2)))) == Left(2)  #454 (line in Coconut source)
    assert run(runError(tryJust(odd, Sem.__pure__(2)))) == Right(Right(2))  #455 (line in Coconut source)
    assert run(runError(catchJust(odd, throw(3), Sem.__pure__))) == Right(1)  #456 (line in Coconut source)
    assert run(runError(catchJust(odd, throw(2), Sem.__pure__))) == Left(2)  #457 (line in Coconut source)
    assert run(runError(fromEither(Left(1)))) == Left(1)  #458 (line in Coconut source)
    assert unIO(runM(runError(fromEitherM(IO.__pure__(Right(1)))))) == Right(1)  #459 (line in Coconut source)
    # (an error in a handler, or after a catch)
    assert run(runError(catch(throw(1), lambda e: throw(e + 1)))) == Left(2)  #461 (line in Coconut source)
    assert run(runError(catch(unit, lambda _: unit).__bind__(lambda _: throw(3)))) == Left(3)  #462 (line in Coconut source)



def test_map_error():  #465 (line in Coconut source)
    m = catch(throw(1), lambda e: Sem.__pure__(e) if e == 1 else throw(e + 1))  #466 (line in Coconut source)
    assert run(runError(mapError(str, m))) == Right(1)  #467 (line in Coconut source)
    assert run(runError(mapError(str, throw(1)))) == Left("1")  #468 (line in Coconut source)
    assert run(runError(mapError(str, catch(throw(2), lambda e: throw(e + 1))))) == Left("3")  #469 (line in Coconut source)



def test_from_exception():  #472 (line in Coconut source)
    hello = MyExc("hello")  #473 (line in Coconut source)
    assert unIO(runM(runError(fromException(throwIO(hello), MyExc)))) == Left(hello)  #474 (line in Coconut source)
    assert unIO(runM(runError(fromException(IO.__pure__(()), MyExc)))) == Right(())  #475 (line in Coconut source)
    assert unIO(runM(runError(fromExceptionVia(str, throwIO(hello))))) == Left("hello")  #476 (line in Coconut source)
    other = raised(_coconut_implicit_lambda(lambda _=None: unIO(runM(runError(fromException(throwIO(hello), OSError))))))  #477 (line in Coconut source)
    assert other is hello, TYPE_CHECKING or _coconut_assert_msg('other is hello', 'other', other, 'hello', hello)  #478 (line in Coconut source)
    inside = fromExceptionSem(embed(throwIO(hello)), MyExc)  #479 (line in Coconut source)
    assert unIO(runFinal(embedToFinal(runError(inside)))) == Left(hello)  #480 (line in Coconut source)
    # (before Resource sees it)
    m = onException(fromException(throwIO(hello), MyExc), trace("released"))  #482 (line in Coconut source)
    assert unIO(runM(runTraceList(runResource(runError(m))))) == (  #483 (line in Coconut source)
        ["released",],  #484 (line in Coconut source)
        Left(hello))  #485 (line in Coconut source)



def test_error_to_io():  #489 (line in Coconut source)
    first = raise_(Error, catch(throw(()), lambda _: unit))  #490 (line in Coconut source)
    assert unIO(runFinal(errorToIOFinal(errorToIOFinal(first)))) == Right(Right(()))  #491 (line in Coconut source)
    second = catch(raise_(Error, throw(())), lambda _: unit)  #492 (line in Coconut source)
    assert unIO(runFinal(errorToIOFinal(errorToIOFinal(second)))) == Left(())  #493 (line in Coconut source)



def test_error_from_thread():  #496 (line in Coconut source)
    started = async_(throw(()))  #497 (line in Coconut source)
    waiting = started.__bind__(await_)  #498 (line in Coconut source)
    assert unIO(runFinal(errorToIOFinal(asyncToIOFinal(waiting)))) == Left(())  #499 (line in Coconut source)
    caught = started.__bind__(lambda a: catch(await_(a), lambda _: Sem.__pure__(Just(()))))  #500 (line in Coconut source)
    assert unIO(runFinal(errorToIOFinal(asyncToIOFinal(caught)))) == Right(Just(()))  #501 (line in Coconut source)


# Resource:



@_coconut_tco  #507 (line in Coconut source)
def _in_pure(m: Sem[T.Any]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[str], (_coconut.typing.Tuple[str, T.Any])]):  #507 (line in Coconut source)
    return _coconut_tail_call_of((run))(  #513 (line in Coconut source)
        (runTraceList)(  #512 (line in Coconut source)
        (runState)("",  #511 (line in Coconut source)
        (runResource)(  #510 (line in Coconut source)
        (runError)(m)))))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_pure)  #507 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def _in_io(m: Sem[T.Any]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[str], (_coconut.typing.Tuple[str, T.Any])]):  #517 (line in Coconut source)
    return _coconut_tail_call_of((unIO))(  #526 (line in Coconut source)
        (runFinal)(  #525 (line in Coconut source)
        (embedToFinal)(  #524 (line in Coconut source)
        (outputToIOMonoid)(lambda x: [x,],  #523 (line in Coconut source)
        (traceToOutput)(  #522 (line in Coconut source)
        (stateToIO)("",  #521 (line in Coconut source)
        (resourceToIOFinal)(  #520 (line in Coconut source)
        (runError)(m))))))))  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_io)  #517 (line in Coconut source)


both_ways = pytest.mark.parametrize("run_it", [_in_pure, _in_io])  #530 (line in Coconut source)

_started = get.__bind__(trace).__bind__(lambda _: put("starting block"))  #532 (line in Coconut source)
_finalizing = get.__bind__(trace).__bind__(lambda _: put("finalized"))  #533 (line in Coconut source)
_failing = _started.__bind__(lambda _: throw(())).__bind__(lambda _: put("don't get here"))  #534 (line in Coconut source)


@both_ways  #537 (line in Coconut source)
@pytest.mark.parametrize("bracket", [bracket, bracketOnError])  #538 (line in Coconut source)
@_coconut_lazy_annotated  #539 (line in Coconut source)
def test_finalizer_runs(run_it: T.Any, bracket: T.Any):  #539 (line in Coconut source)
    m = bracket(put("allocated"), lambda _: _finalizing, lambda _: _failing)  #540 (line in Coconut source)
    assert run_it(m) == (["allocated", "starting block"], ("finalized", Left(())))  #541 (line in Coconut source)



@both_ways  #544 (line in Coconut source)
@_coconut_lazy_annotated  #545 (line in Coconut source)
def test_finalizer_only_on_error(run_it: T.Any):  #545 (line in Coconut source)
    m = bracketOnError(  #546 (line in Coconut source)
        put("allocated"), lambda _: _finalizing, lambda _: _started.__bind__(lambda _: put("done")))  #547 (line in Coconut source)
    assert run_it(m) == (["allocated",], ("done", Right(())))  #549 (line in Coconut source)



@both_ways  #552 (line in Coconut source)
@_coconut_lazy_annotated  #553 (line in Coconut source)
def test_transaction(run_it: T.Any):  #553 (line in Coconut source)
    @_coconut_tco  #554 (line in Coconut source)
    def transaction(m: Sem[T.Any]) -> Sem[T.Any]:  #554 (line in Coconut source)
        return _coconut_tail_call_of(bracketOnError)(  #555 (line in Coconut source)
            trace("begin"),  #556 (line in Coconut source)
            lambda _: trace("roll back"),  #557 (line in Coconut source)
            lambda _: m.__bind__(lambda x: trace("commit").__fmap__(const(x))))  #558 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(transaction, None, lambda: {"Sem": lambda: Sem, "T": lambda: T})  #554 (line in Coconut source)


    assert run_it(transaction(throw(()))) == (["begin", "roll back"], ("", Left(())))  #561 (line in Coconut source)
    assert run_it(transaction(Sem.__pure__(1))) == (["begin", "commit"], ("", Right(1)))  #562 (line in Coconut source)



@both_ways  #565 (line in Coconut source)
@_coconut_lazy_annotated  #566 (line in Coconut source)
def test_nested_brackets(run_it: T.Any):  #566 (line in Coconut source)
    inner = bracket(  #567 (line in Coconut source)
        put("hello 2"),  #568 (line in Coconut source)
        lambda _: get.__bind__(trace).__bind__(lambda _: put("goodbye 2")),  #569 (line in Coconut source)
        lambda _: get.__bind__(trace).__bind__(lambda _: put("RUNNING")).__bind__(lambda _: throw(())))  #570 (line in Coconut source)
    m = bracket(  #572 (line in Coconut source)
        put("hello 1"),  #573 (line in Coconut source)
        lambda _: get.__bind__(trace).__bind__(lambda _: put("finished")),  #574 (line in Coconut source)
        lambda _: get.__bind__(trace).__bind__(lambda _: inner).__bind__(lambda _: put("goodbye 1")))  #575 (line in Coconut source)
    assert run_it(m) == (  #577 (line in Coconut source)
        ["hello 1", "hello 2", "RUNNING", "goodbye 2"], ("finished", Left(())))  #578 (line in Coconut source)



@both_ways  #582 (line in Coconut source)
@_coconut_lazy_annotated  #583 (line in Coconut source)
def test_other_brackets(run_it: T.Any):  #583 (line in Coconut source)
    assert run_it(bracket_(trace("a"), trace("c"), trace("b"))) == (  #584 (line in Coconut source)
        ["a", "b", "c"], ("", Right(())))  #585 (line in Coconut source)
    assert run_it(finally_(throw(1), trace("after"))) == (["after",], ("", Left(1)))  #587 (line in Coconut source)
    assert run_it(onException(throw(1), trace("after"))) == (["after",], ("", Left(1)))  #588 (line in Coconut source)
    traced, result = run_it(onException(Sem.__pure__(1), trace("after")))  #589 (line in Coconut source)
    assert ([*mappend([], traced),], result) == ([], ("", Right(1)))  #590 (line in Coconut source)


# Final, Fixpoint, Async:



@do  #596 (line in Coconut source)
@_coconut_lazy_annotated  #597 (line in Coconut source)
async def _changing_from_thread() -> Sem[T.Any]:  #597 (line in Coconut source)
    await modify(_coconut_complex_partial(_coconut.operator.add, {1: "c"}, 2, ()))  #598 (line in Coconut source)

    @do  #600 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Sem": lambda: not TYPE_CHECKING and Sem, "T": lambda: not TYPE_CHECKING and T})  #601 (line in Coconut source)
    async def in_thread() -> Sem[T.Any]:  #601 (line in Coconut source)
        await modify(_coconut_complex_partial(_coconut.operator.add, {1: "hadabra"}, 2, ()))  #602 (line in Coconut source)
        return throw(1)  #603 (line in Coconut source)


    started = await async_(in_thread())  #605 (line in Coconut source)
    result = await catch(await_(started), lambda e: Sem.__pure__(Just(e)))  #606 (line in Coconut source)
    state = await get  #607 (line in Coconut source)
    return Sem.__pure__((state, result))  #608 (line in Coconut source)



def test_global_state():  #611 (line in Coconut source)
    ref = unIO(newIORef("abra"))  #612 (line in Coconut source)
    result = (  #613 (line in Coconut source)
        (unIO)(  #620 (line in Coconut source)
        (runFinal)(  #619 (line in Coconut source)
        (embedToFinal)(  #618 (line in Coconut source)
        (asyncToIOFinal)(  #617 (line in Coconut source)
        (errorToIOFinal)(  #616 (line in Coconut source)
        (runStateIORef)(ref,  #615 (line in Coconut source)
        _changing_from_thread())))))))  #614 (line in Coconut source)
    assert result == Right(("abrachadabra", Just(1)))  #622 (line in Coconut source)
    ref2 = unIO(newIORef("abra"))  #623 (line in Coconut source)
    assert (  #624 (line in Coconut source)
        (unIO)(  #631 (line in Coconut source)
        (runFinal)(  #630 (line in Coconut source)
        (embedToFinal)(  #629 (line in Coconut source)
        (runStateIORef)(ref2,  #628 (line in Coconut source)
        (errorToIOFinal)(  #627 (line in Coconut source)
        (asyncToIOFinal)(  #626 (line in Coconut source)
        _changing_from_thread()))))))  #625 (line in Coconut source)
        ) == Right(("abrachadabra", Just(1)))  #632 (line in Coconut source)



@do  #635 (line in Coconut source)
@_coconut_lazy_annotated  #636 (line in Coconut source)
async def _losing_traces() -> Sem[Unit]:  #636 (line in Coconut source)
    started = await async_(trace("Global state semantics?"))  #637 (line in Coconut source)
    await catch(trace("What's that?").__bind__(lambda _: throw(())), lambda _: unit)  #638 (line in Coconut source)
    await await_(started)  #639 (line in Coconut source)
    return trace("Nothing at all.")  #640 (line in Coconut source)



def test_local_state():  #643 (line in Coconut source)
    assert (  #644 (line in Coconut source)
        (unIO)(  #650 (line in Coconut source)
        (runFinal)(  #649 (line in Coconut source)
        (runTraceList)(  #648 (line in Coconut source)
        (errorToIOFinal)(  #647 (line in Coconut source)
        (asyncToIOFinal)(  #646 (line in Coconut source)
        _losing_traces())))))  #645 (line in Coconut source)
        ) == (["Nothing at all.",], Right(()))  #651 (line in Coconut source)



def test_async():  #654 (line in Coconut source)
    m = sequenceConcurrently([Sem.__pure__(1), embedFinal(IO.__pure__(2))])  #655 (line in Coconut source)
    assert unIO(runFinal(asyncToIOFinal(m))) == [Just(1), Just(2)]  #656 (line in Coconut source)
    failing = sequenceConcurrently([Sem.__pure__(1), throw("e")])  #657 (line in Coconut source)
    assert unIO(runFinal(asyncToIOFinal(runError(failing)))) == Right(  #658 (line in Coconut source)
        [Just(1), Nothing()])  #659 (line in Coconut source)
    lock = unIO(newEmptyMVar)  #661 (line in Coconut source)
    cancelled = async_(embedFinal(takeMVar(lock))).__bind__(  #662 (line in Coconut source)
        lambda a: cancel(a).__fmap__(const(a)))  #663 (line in Coconut source)
    started = unIO(runFinal(asyncToIOFinal(cancelled)))  #665 (line in Coconut source)
    assert raised(_coconut_implicit_lambda(lambda _=None: unIO(wait(started)))) is not None  #666 (line in Coconut source)



def test_final_to_final():  #669 (line in Coconut source)
    m = embedFinal([1, 2]).__bind__(lambda x: embedFinal([x, x * 10]))  #670 (line in Coconut source)
    assert runFinal(m) == [1, 10, 2, 20]  #671 (line in Coconut source)
    as_list = _coconut_partial(finalToFinal, maybeToList, listToMaybe)  #672 (line in Coconut source)
    assert runFinal(as_list(embedFinal(Just(1)))) == [1,]  #673 (line in Coconut source)
    assert (  #674 (line in Coconut source)
        runFinal(as_list(embedFinal(Nothing()).__bind__(lambda _: embedFinal(Just(1))))) == [])  #675 (line in Coconut source)



def test_fixpoint():  #679 (line in Coconut source)
    ones = mfix(lambda xs: Sem.__pure__(lambda: (1, xs()())[0]))  #680 (line in Coconut source)
    assert (callable)(unIO(runFinal(fixpointToFinal(ones))))  #681 (line in Coconut source)

    @do  #683 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "T": lambda: not TYPE_CHECKING and T, "Sem": lambda: not TYPE_CHECKING and Sem})  #684 (line in Coconut source)
    async def later(result: _coconut.typing.Callable[[], T.Any]) -> Sem[T.Any]:  #684 (line in Coconut source)
        await modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))  #685 (line in Coconut source)
        return Sem.__pure__(lambda n: 1 if n == 0 else n * result()(n - 1))  #686 (line in Coconut source)


    state, factorial = unIO(runFinal(fixpointToFinal(runState(0, mfix(later)))))  #688 (line in Coconut source)
    assert (state, factorial(5)) == (1, 120)  #689 (line in Coconut source)
    failed = unIO(runFinal(fixpointToFinal(runError(mfix(lambda _: throw("e"))))))  #690 (line in Coconut source)
    assert failed == Left("e")  #691 (line in Coconut source)


# Writer:



_told = tell("censoring")  #697 (line in Coconut source)


@_coconut_tco  #700 (line in Coconut source)
def _censoring(censoring: T.Any) -> (_coconut.typing.Tuple[str, T.Any]):  #700 (line in Coconut source)
    _coconut_where_m_0 = _told.__bind__(lambda _: catch(  #706 (line in Coconut source)
        censoring(_coconut.operator.itemgetter((_coconut.slice(4, None))), tell(" not applied").__bind__(lambda _: throw(()))), lambda _: unit))  #707 (line in Coconut source)


    return _coconut_tail_call_of((run))(  #704 (line in Coconut source)
        (runWriter)(  #703 (line in Coconut source)
        (runError)(_coconut_where_m_0)))  #702 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_censoring)  #700 (line in Coconut source)


def test_writer():  #711 (line in Coconut source)
    assert _censoring(censor) == ("censoring not applied", Right(()))  #712 (line in Coconut source)
    applying = lambda func, m: censor(func, try_(m)).__bind__(fromEither)  #713 (line in Coconut source)
    assert _censoring(applying) == ("censoring applied", Right(()))  #714 (line in Coconut source)
    assert run(runWriter(listen(tell("and hear")))) == ("and hear", ("and hear", ()))  #715 (line in Coconut source)
    assert run(runWriter(censor(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), tell("a")).__bind__(lambda _: tell("b")))) == (  #716 (line in Coconut source)
        "Ab", ())  #717 (line in Coconut source)
    passing = tell([1, 2]).__bind__(lambda _: Sem.__pure__((_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), "x")))  #720 (line in Coconut source)
    assert run(runWriter(pass_(passing))) == ([2, 1], "x")  #721 (line in Coconut source)



if TYPE_CHECKING:  #724 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(censor(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), tell(told + "!"))) for [told, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #727 (line in Coconut source)
else:  #724 (line in Coconut source)
    @_coconut_tco  #724 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #724 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #724 (line in Coconut source)
        if TYPE_CHECKING:  #724 (line in Coconut source)
            _coconut_match_set_name_told = _coconut.unmatched  #724 (line in Coconut source)
            told = _coconut.unmatched  #727 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #727 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #724 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #724 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((told, _))', _coconut_match_args, _coconut_match_kwargs)  #724 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_args[0]  #724 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #724 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((told, _))', _coconut_match_args, _coconut_match_kwargs)  #724 (line in Coconut source)
        _coconut_match_set_name_told = _coconut_match_temp_11[0]  #724 (line in Coconut source)
        if _coconut_match_kwargs:  #724 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((told, _))', _coconut_match_args, _coconut_match_kwargs)  #724 (line in Coconut source)
        told = _coconut_match_set_name_told  #724 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #724 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((told, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #724 (line in Coconut source)
        return _coconut_tail_call_of(censor)(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), tell(told + "!"))  #727 (line in Coconut source)

_everything = (  #724 (line in Coconut source)
    tell("a")  #725 (line in Coconut source)
    .__bind__(lambda _: listen(tell("b").__bind__(lambda _: tell("c"))))  #726 (line in Coconut source)
    .__bind__(((lambda _coconut_lambda_arg_0: ([(censor(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), tell(told + "!"))) for [told, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #727 (line in Coconut source)
    .__bind__(lambda _: tell("d")))  #728 (line in Coconut source)


def test_writer_interpreters():  #732 (line in Coconut source)
    expected = ("abcBC!d", ())  #733 (line in Coconut source)
    assert run(runWriter(_everything)) == expected  #734 (line in Coconut source)
    assert run(runWriterAssocR(_everything)) == expected  #735 (line in Coconut source)
    assert unIO(runFinal(writerToIOFinal(_everything))) == expected  #736 (line in Coconut source)
    assert unIO(runFinal(writerToIOAssocRFinal(_everything))) == expected  #737 (line in Coconut source)



def test_writer_tvar_awaited():  #740 (line in Coconut source)
    tvar = unIO(newTVarIO(""))  #741 (line in Coconut source)

    @do  #743 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Sem": lambda: not TYPE_CHECKING and Sem, "T": lambda: not TYPE_CHECKING and T})  #744 (line in Coconut source)
    async def inside() -> Sem[T.Any]:  #744 (line in Coconut source)
        await tell("has been")  #745 (line in Coconut source)
        started = await async_(tell(" received"))  #746 (line in Coconut source)
        return await_(started)  #747 (line in Coconut source)


    m = tell("message ").__bind__(lambda _: listen(inside()))  #749 (line in Coconut source)
    listened, _ = unIO(runFinal(asyncToIOFinal(runWriterTVar(tvar, m))))  #750 (line in Coconut source)
    assert (unIO(readTVarIO(tvar)), listened) == (  #751 (line in Coconut source)
        "message has been received",  #752 (line in Coconut source)
        "has been received")  #753 (line in Coconut source)



@pytest.mark.parametrize("fails", [False, True])  #757 (line in Coconut source)
@_coconut_lazy_annotated  #758 (line in Coconut source)
def test_writer_tvar_after(fails: bool):  #758 (line in Coconut source)
    tvar = unIO(newTVarIO(""))  #759 (line in Coconut source)
    lock = unIO(newEmptyMVar)  #760 (line in Coconut source)

    @do  #762 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Sem": lambda: not TYPE_CHECKING and Sem, "T": lambda: not TYPE_CHECKING and T})  #763 (line in Coconut source)
    async def inside() -> Sem[T.Any]:  #763 (line in Coconut source)
        await tell("has been")  #764 (line in Coconut source)
        started = await async_(  #765 (line in Coconut source)
            embedFinal(takeMVar(lock)).__bind__(lambda _: tell(" received")))  #766 (line in Coconut source)
        return throw(started) if fails else Sem.__pure__(started)  #768 (line in Coconut source)


    m = tell("message ").__bind__(lambda _: listen(inside()))  #770 (line in Coconut source)
    result = unIO(runFinal(errorToIOFinal(asyncToIOFinal(runWriterTVar(tvar, m)))))  #771 (line in Coconut source)
    started = either(ident, _coconut.operator.itemgetter((1)), result)  #772 (line in Coconut source)
    assert either(const("has been"), _coconut.operator.itemgetter((0)), result) == "has been"  #773 (line in Coconut source)
    unIO(putMVar(lock, ()))  #774 (line in Coconut source)
    unIO(wait(started))  #775 (line in Coconut source)
    assert unIO(readTVarIO(tvar)) == "message has been received"  #776 (line in Coconut source)


# Effects of the same kind:



def test_hygiene():  #782 (line in Coconut source)
    # reinterpret's new effect isn't the program's own
    m = (  #784 (line in Coconut source)
        put("mine")  #785 (line in Coconut source)
        .__bind__(lambda _: input)  #786 (line in Coconut source)
        .__bind__(lambda _: input)  #787 (line in Coconut source)
        .__bind__(lambda x: get.__fmap__(lambda y: (x, y))))  #788 (line in Coconut source)
    counted = reinterpret(  #790 (line in Coconut source)
        Input, State, lambda _: modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())).__bind__(lambda _: get), m)  #791 (line in Coconut source)
    assert run(runState("", runState(0, counted))) == ("mine", (2, (2, "mine")))  #793 (line in Coconut source)
    two = raise_(State, modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))).__bind__(lambda _: modify(_coconut_complex_partial(_coconut.operator.add, {1: 10}, 2, ())))  #794 (line in Coconut source)
    assert run(runState(0, runState(0, two))) == (1, (10, ()))  #795 (line in Coconut source)
    assert run(runState(0, subsume(State, two))) == (11, ())  #796 (line in Coconut source)



def test_rewrite():  #799 (line in Coconut source)
    twice = rewrite(Input, Reader, lambda _: Ask(), input)  #800 (line in Coconut source)
    assert run(runReader(1, twice)) == 1  #801 (line in Coconut source)
    assert run(runReader(1, transform(Input, lambda _: Ask(), input))) == 1  #802 (line in Coconut source)



def test_tagged():  #805 (line in Coconut source)
    m = tag("a", State, modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))).__bind__(lambda _: tag("b", State, modify(_coconut_complex_partial(_coconut.operator.add, {1: "!"}, 2, ()))))  #806 (line in Coconut source)
    assert (  #807 (line in Coconut source)
        (run)(  #813 (line in Coconut source)
        (runState)("",  #812 (line in Coconut source)
        (untag)("b", State,  #811 (line in Coconut source)
        (runState)(0,  #810 (line in Coconut source)
        (untag)("a", State, m)))))  #809 (line in Coconut source)
        ) == ("!", (1, ()))  #814 (line in Coconut source)
    assert (  #815 (line in Coconut source)
        (run)((runState)(5, (untag)("c", State,  #817 (line in Coconut source)
        (runState)("", (untag)("b", State, (retag)("a", "c", State, m))))))  #816 (line in Coconut source)
        ) == (6, ("!", ()))  #818 (line in Coconut source)
    assert run(runState(0, untag("x", State, tagged("x", State, put(3))))) == (3, ())  #819 (line in Coconut source)
    assert "State ('a')" in str(raised(_coconut_implicit_lambda(lambda _=None: run(m)))) or "State (a)" in str(  #820 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: run(m))))  #821 (line in Coconut source)
    assert run(runState(0, fromOpaque(State, toOpaque(State, put(3))))) == (3, ())  #823 (line in Coconut source)



def test_bundle():  #826 (line in Coconut source)
    bundle = [State, Error]  #827 (line in Coconut source)
    m = sendBundle(State, bundle, put(1)).__bind__(  #828 (line in Coconut source)
        lambda _: sendBundle(Error, bundle, throw("e")))  #829 (line in Coconut source)
    assert run(runState(0, runError(runBundle(bundle, m)))) == (1, Left("e"))  #831 (line in Coconut source)
    assert run(runState(0, runError(subsumeBundle(bundle, m)))) == (1, Left("e"))  #832 (line in Coconut source)
    assert "isn't in the bundle" in str(raised(_coconut_implicit_lambda(lambda _=None: run(sendBundle(Reader, bundle, ask)))))  #833 (line in Coconut source)



def test_run_embedded():  #836 (line in Coconut source)
    assert unIO(runM(runEmbedded(IO.__pure__, embed(3)))) == 3  #837 (line in Coconut source)


# Tactics:



class Twofold(_coconut.NamedTuple("Twofold", [("action", 'Action[T.Any]'), ("func", '_coconut.typing.Callable[[T.Any], Action[T.Any]]')]), Effect[T.Any]):  #843 (line in Coconut source)
    __slots__ = ()  #843 (line in Coconut source)
    _coconut_is_data = True  #843 (line in Coconut source)
    __match_args__ = ('action', 'func')  #843 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #843 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #843 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #843 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #843 (line in Coconut source)
    def __eq__(self, other):  #843 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #843 (line in Coconut source)
    def __hash__(self):  #843 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #843 (line in Coconut source)
    if not TYPE_CHECKING:  #843 (line in Coconut source)
        action: Action[T.Any]  #843 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], Action[T.Any]]  #843 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #843 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #843 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #843 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #843 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #843 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action, func,) = _coconut.data_field_getters(2)  #843 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #843 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #843 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #843 (line in Coconut source)
        __iter_getitem__ = None  #843 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action', 'func'))  #843 (line in Coconut source)


def test_tactics():  #846 (line in Coconut source)
    simple = _coconut_lambda_partial(interpretH,  #847 (line in Coconut source)
        Twofold, lambda op: runTSimple(op.action).__bind__(_coconut_partial(bindTSimple, op.func)))  #848 (line in Coconut source)
    adding = send(Twofold(Sem.__pure__(5), lambda x: Sem.__pure__(9 + x)))  #850 (line in Coconut source)
    assert run(simple(adding)) == 14  #851 (line in Coconut source)
    # (the same interpreter goes on inside, with the state of the ones before)
    nested = send(  #853 (line in Coconut source)
        Twofold(put(1).__bind__(lambda _: adding), lambda x: modify(_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())).__bind__(lambda _: adding)))  #854 (line in Coconut source)
    assert run(simple(runState(0, nested))) == (15, 14)  #856 (line in Coconut source)
    assert run(runState(0, simple(nested))) == (15, 14)  #857 (line in Coconut source)


# Scoped:



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #863 (line in Coconut source)
class E(Effect[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #863 (line in Coconut source)
    """An effect with two operations."""  #864 (line in Coconut source)


class E1(_coconut.collections.namedtuple("E1", ()), E[int]):  #867 (line in Coconut source)
    __slots__ = ()  #867 (line in Coconut source)
    _coconut_is_data = True  #867 (line in Coconut source)
    __match_args__ = ()  #867 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #867 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #867 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #867 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #867 (line in Coconut source)
    def __eq__(self, other):  #867 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #867 (line in Coconut source)
    def __hash__(self):  #867 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #867 (line in Coconut source)
    if not TYPE_CHECKING:  #867 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #867 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #867 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #867 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #867 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #867 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #867 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #867 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #867 (line in Coconut source)
        __iter_getitem__ = None  #867 (line in Coconut source)

class E2(_coconut.collections.namedtuple("E2", ()), E[int]):  #868 (line in Coconut source)
    __slots__ = ()  #868 (line in Coconut source)
    _coconut_is_data = True  #868 (line in Coconut source)
    __match_args__ = ()  #868 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #868 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #868 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #868 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #868 (line in Coconut source)
    def __eq__(self, other):  #868 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #868 (line in Coconut source)
    def __hash__(self):  #868 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #868 (line in Coconut source)
    if not TYPE_CHECKING:  #868 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #868 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #868 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #868 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #868 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #868 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #868 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #868 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #868 (line in Coconut source)
        __iter_getitem__ = None  #868 (line in Coconut source)

class F(_coconut.collections.namedtuple("F", ()), Effect[int]):  #869 (line in Coconut source)
    __slots__ = ()  #869 (line in Coconut source)
    _coconut_is_data = True  #869 (line in Coconut source)
    __match_args__ = ()  #869 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #869 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #869 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #869 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #869 (line in Coconut source)
    def __eq__(self, other):  #869 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #869 (line in Coconut source)
    def __hash__(self):  #869 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #869 (line in Coconut source)
    if not TYPE_CHECKING:  #869 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #869 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #869 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #869 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #869 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #869 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #869 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #869 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #869 (line in Coconut source)
        __iter_getitem__ = None  #869 (line in Coconut source)



@do  #872 (line in Coconut source)
@_coconut_lazy_annotated  #873 (line in Coconut source)
async def _scoped_twice() -> Sem[(_coconut.typing.Tuple[int, int])]:  #873 (line in Coconut source)
    i1 = await E1()  #874 (line in Coconut source)
    i2 = await scoped(E, 23, E1())  #875 (line in Coconut source)
    return Sem.__pure__((i1, i2))  #876 (line in Coconut source)



def test_scoped_with():  #879 (line in Coconut source)
    @_coconut_tco  #880 (line in Coconut source)
    def withResource(n: int, use: T.Any) -> Sem[T.Any]:  #880 (line in Coconut source)
        return _coconut_tail_call_of(embed(newTVarIO(n)).__bind__)(lambda tvar: interpret(F, lambda _: embed(  #881 (line in Coconut source)
            atomically(writeTVar(tvar, 7))  #882 (line in Coconut source)
            ).__fmap__(const(5)), use(tvar)))  #883 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResource, None, lambda: {"int": lambda: int, "T": lambda: T, "Sem": lambda: Sem})  #880 (line in Coconut source)


    if TYPE_CHECKING:  #885 (line in Coconut source)
        @_coconut_tco  #885 (line in Coconut source)
        def handler(tvar: T.Any, op: _coconut.typing.Union[E1, E2]) -> Sem[T.Any]:  #885 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #885 (line in Coconut source)
                if _coconut.isinstance(op, E1) or _coconut.isinstance(op, E2):  #885 (line in Coconut source)
                    pass  #885 (line in Coconut source)
                else:  #885 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #885 (line in Coconut source)
            if _coconut.isinstance(op, E1):  #887 (line in Coconut source)
                return embed(readTVarIO(tvar)).__bind__(lambda i: F().__bind__(lambda j: (  #887 (line in Coconut source)
                    embed(readTVarIO(tvar)).__bind__(lambda k: pureT((i + j + 10, k)[0])))))  #888 (line in Coconut source)
            if _coconut.isinstance(op, E2):  #890 (line in Coconut source)
                return pureT(-1)  #890 (line in Coconut source)

            raise _coconut.NotImplementedError  #885 (line in Coconut source)
    else:  #885 (line in Coconut source)
        @_coconut_tco  #885 (line in Coconut source)
        @_coconut_match_params('2 tvar, op', {"tvar": 'T.Any', "op": '_coconut.typing.Union[E1, E2]', "return": 'Sem[T.Any]'}, closure={"T": lambda: T, "_coconut": lambda: _coconut, "E1": lambda: E1, "E2": lambda: E2, "Sem": lambda: Sem})  #885 (line in Coconut source)
        def handler(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #885 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #885 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #885 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #885 (line in Coconut source)
            if not _coconut_match_check_3:  #887 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tvar" not in _coconut_match_kwargs):  #887 (line in Coconut source)
                    _coconut_match_set_name_tvar = _coconut_match_args[0]  #887 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #887 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, E1 if TYPE_CHECKING or _coconut_type(E1) is _coconut_type else _coconut_checkable(E1)):  #887 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, E1, 'E1', 0)  #887 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #887 (line in Coconut source)
                            if not _coconut_match_kwargs:  #887 (line in Coconut source)
                                _coconut_match_check_3 = True  #887 (line in Coconut source)
                if _coconut_match_check_3:  #887 (line in Coconut source)
                    tvar = _coconut_match_set_name_tvar  #887 (line in Coconut source)

                    return _coconut_tail_call_of(embed(readTVarIO(tvar)).__bind__)(lambda i: F().__bind__(lambda j: (  #887 (line in Coconut source)
                        embed(readTVarIO(tvar)).__bind__(lambda k: pureT((i + j + 10, k)[0])))))  #888 (line in Coconut source)

            if not _coconut_match_check_3:  #890 (line in Coconut source)
                if _coconut_match_args_len == 2:  #890 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #890 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, E2 if TYPE_CHECKING or _coconut_type(E2) is _coconut_type else _coconut_checkable(E2)):  #890 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, E2, 'E2', 0)  #890 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #890 (line in Coconut source)
                            if not _coconut_match_kwargs:  #890 (line in Coconut source)
                                _coconut_match_check_3 = True  #890 (line in Coconut source)
                if _coconut_match_check_3:  #890 (line in Coconut source)

                    return _coconut_tail_call_of(pureT)(-1)  #890 (line in Coconut source)


            if _coconut_match_check_3 is False:  #885 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handler', _coconut_match_args, _coconut_match_kwargs)  #885 (line in Coconut source)




    m = scoped(E, 20, _scoped_twice())  #892 (line in Coconut source)
    assert unIO(runM(interpretScopedWithH(E, [F,], withResource, handler, m))) == (35, 38)  #893 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #896 (line in Coconut source)
class HO(Effect[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #896 (line in Coconut source)
    """An effect with an action inside an operation."""  #897 (line in Coconut source)


class Inc(_coconut.NamedTuple("Inc", [("action", 'Action[T.Any]')]), HO[T.Any]):  #900 (line in Coconut source)
    __slots__ = ()  #900 (line in Coconut source)
    _coconut_is_data = True  #900 (line in Coconut source)
    __match_args__ = ('action',)  #900 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #900 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #900 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #900 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #900 (line in Coconut source)
    def __eq__(self, other):  #900 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #900 (line in Coconut source)
    def __hash__(self):  #900 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #900 (line in Coconut source)
    if not TYPE_CHECKING:  #900 (line in Coconut source)
        action: Action[T.Any]  #900 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #900 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #900 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #900 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #900 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #900 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #900 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #900 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #900 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #900 (line in Coconut source)
        __iter_getitem__ = None  #900 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #900 (line in Coconut source)
class Ret(_coconut.collections.namedtuple("Ret", ()), HO[int]):  #901 (line in Coconut source)
    __slots__ = ()  #901 (line in Coconut source)
    _coconut_is_data = True  #901 (line in Coconut source)
    __match_args__ = ()  #901 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #901 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #901 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #901 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #901 (line in Coconut source)
    def __eq__(self, other):  #901 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #901 (line in Coconut source)
    def __hash__(self):  #901 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #901 (line in Coconut source)
    if not TYPE_CHECKING:  #901 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #901 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #901 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #901 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #901 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #901 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #901 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #901 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #901 (line in Coconut source)
        __iter_getitem__ = None  #901 (line in Coconut source)



def test_scoped_switching():  #904 (line in Coconut source)
    if TYPE_CHECKING:  #905 (line in Coconut source)
        @_coconut_tco  #905 (line in Coconut source)
        def handler(n: int, op: _coconut.typing.Union[Inc, Ret]) -> Sem[T.Any]:  #905 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #905 (line in Coconut source)
                if _coconut.isinstance(op, Inc) or _coconut.isinstance(op, Ret):  #905 (line in Coconut source)
                    pass  #905 (line in Coconut source)
                else:  #905 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #905 (line in Coconut source)
            if _coconut.isinstance(op, Inc):  #907 (line in Coconut source)
                action = op.action  #907 (line in Coconut source)
                return runT(action).__bind__(_coconut_partial(interpretH, HO, _coconut_partial(handler, n + 1)))  #907 (line in Coconut source)
            if _coconut.isinstance(op, Ret):  #908 (line in Coconut source)
                return pureT(n)  #908 (line in Coconut source)

            raise _coconut.NotImplementedError  #905 (line in Coconut source)
    else:  #905 (line in Coconut source)
        @_coconut_tco  #905 (line in Coconut source)
        @_coconut_match_params('2 n, op', {"n": 'int', "op": '_coconut.typing.Union[Inc, Ret]', "return": 'Sem[T.Any]'}, closure={"int": lambda: int, "_coconut": lambda: _coconut, "Inc": lambda: Inc, "Ret": lambda: Ret, "Sem": lambda: Sem, "T": lambda: T})  #905 (line in Coconut source)
        def handler(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #905 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #905 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #905 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #905 (line in Coconut source)
            if not _coconut_match_check_4:  #907 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #907 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #907 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #907 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Inc if TYPE_CHECKING or _coconut_type(Inc) is _coconut_type else _coconut_checkable(Inc)):  #907 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, Inc, 'Inc', 1)  #907 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #907 (line in Coconut source)
                            _coconut_match_set_name_action = _coconut_match_temp_17[0]  #907 (line in Coconut source)
                            if not _coconut_match_kwargs:  #907 (line in Coconut source)
                                _coconut_match_check_4 = True  #907 (line in Coconut source)
                if _coconut_match_check_4:  #907 (line in Coconut source)
                    n = _coconut_match_set_name_n  #907 (line in Coconut source)
                    action = _coconut_match_set_name_action  #907 (line in Coconut source)

                    return _coconut_tail_call_of(runT(action).__bind__)(_coconut_partial(interpretH, HO, _coconut_partial(handler, n + 1)))  #907 (line in Coconut source)

            if not _coconut_match_check_4:  #908 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #908 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #908 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #908 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Ret if TYPE_CHECKING or _coconut_type(Ret) is _coconut_type else _coconut_checkable(Ret)):  #908 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, Ret, 'Ret', 0)  #908 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #908 (line in Coconut source)
                            if not _coconut_match_kwargs:  #908 (line in Coconut source)
                                _coconut_match_check_4 = True  #908 (line in Coconut source)
                if _coconut_match_check_4:  #908 (line in Coconut source)
                    n = _coconut_match_set_name_n  #908 (line in Coconut source)

                    return _coconut_tail_call_of(pureT)(n)  #908 (line in Coconut source)


            if _coconut_match_check_4 is False:  #905 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handler', _coconut_match_args, _coconut_match_kwargs)  #905 (line in Coconut source)




    m = scoped_(HO, Inc(Ret()))  #910 (line in Coconut source)
    assert run(interpretScopedH(HO, lambda _, use: use(1), handler, m)) == 2  #911 (line in Coconut source)



class Esc(_coconut.collections.namedtuple("Esc", ()), Effect[int]):  #914 (line in Coconut source)
    __slots__ = ()  #914 (line in Coconut source)
    _coconut_is_data = True  #914 (line in Coconut source)
    __match_args__ = ()  #914 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #914 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #914 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #914 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #914 (line in Coconut source)
    def __eq__(self, other):  #914 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #914 (line in Coconut source)
    def __hash__(self):  #914 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #914 (line in Coconut source)
    if not TYPE_CHECKING:  #914 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #914 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #914 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #914 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #914 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #914 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #914 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #914 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #914 (line in Coconut source)
        __iter_getitem__ = None  #914 (line in Coconut source)

class Indirect(_coconut.collections.namedtuple("Indirect", ()), Effect[int]):  #915 (line in Coconut source)
    __slots__ = ()  #915 (line in Coconut source)
    _coconut_is_data = True  #915 (line in Coconut source)
    __match_args__ = ()  #915 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #915 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #915 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #915 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #915 (line in Coconut source)
    def __eq__(self, other):  #915 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #915 (line in Coconut source)
    def __hash__(self):  #915 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #915 (line in Coconut source)
    if not TYPE_CHECKING:  #915 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #915 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #915 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #915 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #915 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #915 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #915 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #915 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #915 (line in Coconut source)
        __iter_getitem__ = None  #915 (line in Coconut source)



def test_scoped_depth():  #918 (line in Coconut source)
    m = scoped(Esc, 2, interpret(Indirect, lambda _: Esc(), scoped(Esc, 1, Indirect())))  #919 (line in Coconut source)
    use_it = lambda param, use: use(param)  #920 (line in Coconut source)
    assert run(interpretScoped(Esc, use_it, lambda i, _: Sem.__pure__(i), m)) == 2  #921 (line in Coconut source)
    assert run(interpretScopedH_(Esc, use_it, lambda i, _: pureT(i), m)) == 2  #922 (line in Coconut source)
    assert run(interpretScopedAs(Esc, Sem.__pure__, lambda i, _: Sem.__pure__(i), m)) == 2  #923 (line in Coconut source)
    assert run((interpretScoped)(  #924 (line in Coconut source)
        Esc, use_it, lambda i, _: Sem.__pure__(i),  #925 (line in Coconut source)
        rescope(Esc, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), m)  #924 (line in Coconut source)
        )) == 3  #926 (line in Coconut source)
    assert run(runScoped(  #927 (line in Coconut source)
        Esc, use_it, lambda i, inner: interpret(Esc, lambda _: Sem.__pure__(i), inner), m  #928 (line in Coconut source)
        )) == 2  #929 (line in Coconut source)



def test_scoped_is_local():  #932 (line in Coconut source)
    # (each scope has a state of its own, and the program's isn't in the way)
    counter = scoped(Esc, 10, Esc().__bind__(lambda _: Esc()))  #934 (line in Coconut source)
    m = put(100).__bind__(lambda _: counter).__bind__(lambda x: counter.__fmap__(lambda y: (x, y)))  #935 (line in Coconut source)
    interpreted = interpretScopedWith(  #936 (line in Coconut source)
        Esc,  #937 (line in Coconut source)
        [State,],  #938 (line in Coconut source)
        lambda n, use: evalState(n, use(())),  #939 (line in Coconut source)
        lambda _, _op: modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())).__bind__(lambda _: get),  #940 (line in Coconut source)
        m)  #941 (line in Coconut source)
    assert run(runState(0, interpreted)) == (100, (12, 12))  #943 (line in Coconut source)
