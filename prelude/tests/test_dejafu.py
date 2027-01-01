#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7c476367

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_dejafu.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Test.DejaFu, which are also tests of what the prelude makes from
MVars, IORefs, TVars, and exceptions.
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



import random  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

import prelude.Test.HUnit.DejaFu as HUnitDejaFu  #11 (line in Coconut source)
import prelude.Test.Tasty as Tasty  #12 (line in Coconut source)
import prelude.Test.Tasty.DejaFu as TastyDejaFu  #13 (line in Coconut source)
from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.classes import seqM  #14 (line in Coconut source)
from prelude.base.do_notation import do  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.io import unIO  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #18 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #18 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #18 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #18 (line in Coconut source)
from prelude.Control.Concurrent import waitThread  #18 (line in Coconut source)
from prelude.Control.Concurrent import yield_  #18 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #21 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrently  #21 (line in Coconut source)
from prelude.Control.Concurrent.Async import race  #21 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #21 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #21 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #22 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #22 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #22 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import isEmptyMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import swapMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryReadMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryTakeMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.QSem import newQSem  #37 (line in Coconut source)
from prelude.Control.Concurrent.QSem import signalQSem  #37 (line in Coconut source)
from prelude.Control.Concurrent.QSem import waitQSem  #37 (line in Coconut source)
from prelude.Control.Concurrent.QSemN import newQSemN  #38 (line in Coconut source)
from prelude.Control.Concurrent.QSemN import signalQSemN  #38 (line in Coconut source)
from prelude.Control.Concurrent.QSemN import waitQSemN  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM import check as checkSTM  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar_  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTQueueIO  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTQueue  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTQueue  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #39 (line in Coconut source)
from prelude.Control.Exception import MaskedInterruptible  #51 (line in Coconut source)
from prelude.Control.Exception import Unmasked  #51 (line in Coconut source)
from prelude.Control.Exception import bracket_  #51 (line in Coconut source)
from prelude.Control.Exception import finally_  #51 (line in Coconut source)
from prelude.Control.Exception import getMaskingState  #51 (line in Coconut source)
from prelude.Control.Exception import interruptible  #51 (line in Coconut source)
from prelude.Control.Exception import mask  #51 (line in Coconut source)
from prelude.Control.Exception import mask_  #51 (line in Coconut source)
from prelude.Control.Exception import throwIO  #51 (line in Coconut source)
from prelude.Control.Exception import throwTo  #51 (line in Coconut source)
from prelude.Control.Exception import try_  #51 (line in Coconut source)
from prelude.Control.Exception import uninterruptibleMask_  #51 (line in Coconut source)
from prelude.Control.Lens import set  #65 (line in Coconut source)
from prelude.Control.Lens import view  #65 (line in Coconut source)
from prelude.Control.Monad import mapM  #66 (line in Coconut source)
from prelude.Control.Monad import mapM_  #66 (line in Coconut source)
from prelude.Data.IORef import IORef  #67 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #67 (line in Coconut source)
from prelude.Data.IORef import atomicWriteIORef  #67 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #67 (line in Coconut source)
from prelude.Data.IORef import newIORef  #67 (line in Coconut source)
from prelude.Data.IORef import readIORef  #67 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #67 (line in Coconut source)
from prelude.System.Random import mkStdGen  #76 (line in Coconut source)
from prelude.System.Timeout import timeout  #77 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.DejaFu")  # NOQA (all of it is tested)  #78 (line in Coconut source)
from prelude.Test.DejaFu import *  # NOQA (all of it is tested)  #78 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #78 (line in Coconut source)
from prelude.Test.DejaFu.Conc import Scheduler  #79 (line in Coconut source)
from prelude.Test.DejaFu.Conc import _execute  #79 (line in Coconut source)
from prelude.Test.DejaFu.Conc import makeNonPreemptive  #79 (line in Coconut source)
from prelude.Test.DejaFu.Conc import randomSched  #79 (line in Coconut source)
from prelude.Test.DejaFu.Conc import randomSchedNP  #79 (line in Coconut source)
from prelude.Test.DejaFu.Conc import roundRobinSched  #79 (line in Coconut source)
from prelude.Test.DejaFu.Conc import roundRobinSchedNP  #79 (line in Coconut source)
from prelude.Test.DejaFu.Conc import runConcurrent  #79 (line in Coconut source)
from prelude.Test.DejaFu.Conc import showTrace  #79 (line in Coconut source)
from prelude.Test.DejaFu.Internal import tidOf  #90 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import CounterExample  #91 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import NoExpectedFailure  #91 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import Sig  #91 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import check  #91 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import check_  #91 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import checkFor  #91 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import counterExamples  #91 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import equivalentTo  #91 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import expectFailure  #91 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import refines  #91 (line in Coconut source)
from prelude.Test.DejaFu.Refinement import strictlyRefines  #91 (line in Coconut source)
from prelude.Test.DejaFu.SCT import resultsSet  #104 (line in Coconut source)
from prelude.Test.DejaFu.SCT import resultsSetWithSettings  #104 (line in Coconut source)
from prelude.Test.DejaFu.SCT import runSCT  #104 (line in Coconut source)
from prelude.Test.DejaFu.SCT import runSCTWithSettings  #104 (line in Coconut source)
from prelude.Test.DejaFu.Types import LiftIO  #107 (line in Coconut source)
from prelude.Test.HUnit import runTestTT  #108 (line in Coconut source)
from prelude.tests.helpers import raised  #109 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def results(  #112 (line in Coconut source)
    program: Program[T.Any],  #113 (line in Coconut source)
    way: Way=defaultWay,  #114 (line in Coconut source)
    memtype: MemType=defaultMemType  #115 (line in Coconut source)
    ) -> T.List[str]:  #116 (line in Coconut source)
    """All of the results of a program, sorted by how they're written."""  #117 (line in Coconut source)
    return _coconut_tail_call_of(sorted)((repr(x) for x in unIO(resultsSet(way, memtype, program))))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(results)  #112 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def these(*xs: T.Any) -> T.List[str]:  #121 (line in Coconut source)
    """What results gives for a program that always has one of these results."""  #122 (line in Coconut source)
    return _coconut_tail_call_of(sorted)((repr(Right(x)) for x in xs))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(these)  #121 (line in Coconut source)


DEADLOCK = repr(Left(Deadlock()))  #126 (line in Coconut source)


# Programs:


@do  #132 (line in Coconut source)
@_coconut_lazy_annotated  #133 (line in Coconut source)
async def two_writers() -> IO[int]:  #133 (line in Coconut source)
    var = await newEmptyMVar  #134 (line in Coconut source)
    await forkIO(putMVar(var, 1))  #135 (line in Coconut source)
    await forkIO(putMVar(var, 2))  #136 (line in Coconut source)
    return readMVar(var)  #137 (line in Coconut source)



@do  #140 (line in Coconut source)
@_coconut_lazy_annotated  #141 (line in Coconut source)
async def lost_update() -> IO[int]:  #141 (line in Coconut source)
    done = await newEmptyMVar  #142 (line in Coconut source)
    ref = await newIORef(0)  #143 (line in Coconut source)
    await forkIO((seqM)(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), putMVar(done, ())))  #144 (line in Coconut source)
    await modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #145 (line in Coconut source)
    await takeMVar(done)  #146 (line in Coconut source)
    return readIORef(ref)  #147 (line in Coconut source)



@do  #150 (line in Coconut source)
@_coconut_lazy_annotated  #151 (line in Coconut source)
async def no_lost_update() -> IO[int]:  #151 (line in Coconut source)
    done = await newEmptyMVar  #152 (line in Coconut source)
    ref = await newIORef(0)  #153 (line in Coconut source)
    await forkIO((seqM)(atomicModifyIORef(ref, lambda x: (x + 1, ())), putMVar(done, ())))  #154 (line in Coconut source)
    await atomicModifyIORef(ref, lambda x: (x + 1, ()))  #155 (line in Coconut source)
    await takeMVar(done)  #156 (line in Coconut source)
    return readIORef(ref)  #157 (line in Coconut source)



@do  #160 (line in Coconut source)
@_coconut_lazy_annotated  #161 (line in Coconut source)
async def store_buffering() -> IO[(_coconut.typing.Tuple[int, int])]:  #161 (line in Coconut source)
    x, y = (await newIORef(0), await newIORef(0))  #162 (line in Coconut source)
    a, b = (await newEmptyMVar, await newEmptyMVar)  #163 (line in Coconut source)
    await forkIO((seqM)(writeIORef(x, 1), ((bind)(readIORef(y), _coconut_partial(putMVar, a)))))  #164 (line in Coconut source)
    await forkIO((seqM)(writeIORef(y, 1), ((bind)(readIORef(x), _coconut_partial(putMVar, b)))))  #165 (line in Coconut source)
    p = await takeMVar(a)  #166 (line in Coconut source)
    q = await takeMVar(b)  #167 (line in Coconut source)
    return pure((p, q))  #168 (line in Coconut source)



@do  #171 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
async def message_passing() -> IO[Maybe[int]]:  #172 (line in Coconut source)
    """Whether data that's written before a flag can be seen after it."""  #173 (line in Coconut source)
    data_ref, flag = (await newIORef(0), await newIORef(False))  #174 (line in Coconut source)
    await forkIO((seqM)(writeIORef(data_ref, 1), writeIORef(flag, True)))  #175 (line in Coconut source)
    ready = await readIORef(flag)  #176 (line in Coconut source)
    found = await readIORef(data_ref)  #177 (line in Coconut source)
    return pure(Just(found) if ready else nothing)  #178 (line in Coconut source)



@do  #181 (line in Coconut source)
@_coconut_lazy_annotated  #182 (line in Coconut source)
async def lock_order() -> IO[int]:  #182 (line in Coconut source)
    a, b = (await newMVar(()), await newMVar(()))  #183 (line in Coconut source)
    done = await newEmptyMVar  #184 (line in Coconut source)
    await forkIO(  #185 (line in Coconut source)
        (seqM)(  #187 (line in Coconut source)
        (seqM)((seqM)((seqM)(takeMVar(a), takeMVar(b)), putMVar(b, ())), putMVar(a, ())),  #186 (line in Coconut source)
        putMVar(done, ())))  #187 (line in Coconut source)
    await takeMVar(b)  #189 (line in Coconut source)
    await takeMVar(a)  #190 (line in Coconut source)
    await putMVar(a, ())  #191 (line in Coconut source)
    await putMVar(b, ())  #192 (line in Coconut source)
    await takeMVar(done)  #193 (line in Coconut source)
    return pure(5)  #194 (line in Coconut source)


# What programs can do:



def test_mvars() -> None:  #200 (line in Coconut source)
    assert results(two_writers()) == these(1, 2)  #201 (line in Coconut source)
    assert results(lock_order()) == sorted([DEADLOCK, *these(5)])  #202 (line in Coconut source)
    assert results((bind)(newEmptyMVar, takeMVar)) == [DEADLOCK,]  #203 (line in Coconut source)
    assert results((bind)(newMVar(1), (lambda var: putMVar(var, 2)))) == [DEADLOCK,]  #204 (line in Coconut source)
    assert results((bind)(newMVar(1), (lambda var: swapMVar(var, 2)))) == these(1)  #205 (line in Coconut source)
    assert results((bind)(newEmptyMVar, isEmptyMVar)) == these(True)  #206 (line in Coconut source)
    assert results((bind)(newEmptyMVar, tryTakeMVar)) == these(nothing)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mvars)  #200 (line in Coconut source)


def test_iorefs() -> None:  #210 (line in Coconut source)
    assert results(lost_update()) == these(1, 2)  #211 (line in Coconut source)
    assert results(no_lost_update()) == these(2)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_iorefs)  #210 (line in Coconut source)


def test_memory_models() -> None:  #215 (line in Coconut source)
    models = [SequentialConsistency(), TotalStoreOrder(), PartialStoreOrder()]  #216 (line in Coconut source)
    in_order = these((0, 1), (1, 0), (1, 1))  #217 (line in Coconut source)
    assert [results(store_buffering(), memtype=m) for m in models] == [  #218 (line in Coconut source)
        in_order,  #219 (line in Coconut source)
        these((0, 0), (0, 1), (1, 0), (1, 1)),  #220 (line in Coconut source)
        these((0, 0), (0, 1), (1, 0), (1, 1))]  #221 (line in Coconut source)
    assert [results(message_passing(), memtype=m) for m in models] == [  #223 (line in Coconut source)
        these(nothing, Just(1)),  #224 (line in Coconut source)
        these(nothing, Just(1)),  #225 (line in Coconut source)
        these(nothing, Just(0), Just(1))]  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_memory_models)  #215 (line in Coconut source)


@do  #230 (line in Coconut source)
@_coconut_lazy_annotated  #231 (line in Coconut source)
async def waiting_for_both() -> IO[int]:  #231 (line in Coconut source)
    a, b = (await newTVarIO(0), await newTVarIO(0))  #232 (line in Coconut source)
    await forkIO(atomically(writeTVar(a, 1)))  #233 (line in Coconut source)
    await forkIO(atomically(writeTVar(b, 2)))  #234 (line in Coconut source)
    return atomically((bind)(readTVar(a), (lambda x: (bind)(readTVar(b),  #235 (line in Coconut source)
        (lambda y: (seqM)(checkSTM(x > 0 and y > 0), pure(x + y)))))))  #236 (line in Coconut source)



@do  #240 (line in Coconut source)
@_coconut_lazy_annotated  #241 (line in Coconut source)
async def queued() -> IO[T.Any]:  #241 (line in Coconut source)
    queue = await newTQueueIO  #242 (line in Coconut source)
    await forkIO(mapM_(lambda x: atomically(writeTQueue(queue, x)), [1, 2]))  #243 (line in Coconut source)
    x = await atomically(readTQueue(queue))  #244 (line in Coconut source)
    y = await atomically(readTQueue(queue))  #245 (line in Coconut source)
    return pure((x, y))  #246 (line in Coconut source)



def test_stm() -> None:  #249 (line in Coconut source)
    assert results(waiting_for_both()) == these(3)  #250 (line in Coconut source)
    assert results((bind)(newTVarIO(0),  #251 (line in Coconut source)
        (lambda tvar: atomically((bind)(readTVar(tvar), (lambda x: checkSTM(x > 0)))))  #252 (line in Coconut source)
        )) == [DEADLOCK,]  #253 (line in Coconut source)
    assert results((bind)(newTVarIO(0),  #254 (line in Coconut source)
        (lambda tvar: (seqM)(forkIO(atomically(modifyTVar_(tvar, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))), readTVarIO(tvar)))  #255 (line in Coconut source)
        )) == these(0, 1)  #256 (line in Coconut source)
    assert results(queued()) == these((1, 2))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stm)  #249 (line in Coconut source)


@do  #260 (line in Coconut source)
@_coconut_lazy_annotated  #261 (line in Coconut source)
async def killed(wrap: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]) -> IO[str]:  #261 (line in Coconut source)
    """What a thread that's killed does, if wrap changes how it runs."""  #262 (line in Coconut source)
    log = await newIORef("")  #263 (line in Coconut source)
    say = lambda x: atomicModifyIORef(log, lambda xs: (xs + x, ()))  #264 (line in Coconut source)
    tid = await forkIO(wrap(finally_((seqM)(say("a"), say("b")), say("c"))))  #265 (line in Coconut source)
    await killThread(tid)  #266 (line in Coconut source)
    await waitThread(tid)  #267 (line in Coconut source)
    said = await readIORef(log)  #268 (line in Coconut source)
    return pure(said)  #269 (line in Coconut source)



def test_asynchronous_exceptions() -> None:  #272 (line in Coconut source)
    assert results(killed(ident)) == these("", "abc", "ac", "c")  #273 (line in Coconut source)
    # (it can still be killed before the mask, but not inside of it)
    assert results(killed(mask_)) == these("", "abc")  #275 (line in Coconut source)
    assert results(killed(uninterruptibleMask_)) == these("", "abc")  #276 (line in Coconut source)
    assert results(killed(lambda io: mask_(interruptible(io)))) == these("", "abc", "ac", "c")  #277 (line in Coconut source)
    assert results(  #278 (line in Coconut source)
        (bind)(myThreadId, (lambda tid: try_(throwTo(tid, ValueError("me")), ValueError)))  #279 (line in Coconut source)
        ) == these(Left(ValueError("me")))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_asynchronous_exceptions)  #272 (line in Coconut source)


@do  #283 (line in Coconut source)
@_coconut_lazy_annotated  #284 (line in Coconut source)
async def forked_masked() -> IO[T.Any]:  #284 (line in Coconut source)
    var = await newEmptyMVar  #285 (line in Coconut source)
    await mask(lambda restore: forkIO((bind)(getMaskingState,  #286 (line in Coconut source)
        (lambda inside: (bind)(restore(getMaskingState),  #287 (line in Coconut source)
            (lambda outside: putMVar(var, (inside, outside))))))))  #288 (line in Coconut source)
    return takeMVar(var)  #291 (line in Coconut source)



def test_masking() -> None:  #294 (line in Coconut source)
    assert results(getMaskingState) == these(Unmasked())  #295 (line in Coconut source)
    assert results(mask_(getMaskingState)) == these(MaskedInterruptible())  #296 (line in Coconut source)
    assert results(mask_(interruptible(getMaskingState))) == these(Unmasked())  #297 (line in Coconut source)
    assert results(forked_masked()) == these((MaskedInterruptible(), Unmasked()))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_masking)  #294 (line in Coconut source)


def test_exceptions() -> None:  #301 (line in Coconut source)
    assert results(throwIO(KeyError("no"))) == [  #302 (line in Coconut source)
        repr(Left(UncaughtException(KeyError("no")))),]  #303 (line in Coconut source)
    assert results(try_(throwIO(KeyError("no")), KeyError)) == these(  #305 (line in Coconut source)
        Left(KeyError("no")))  #306 (line in Coconut source)
    # (raised by functions, not by throwIO)
    empty: T.Dict[str, int] = {}  #309 (line in Coconut source)
    assert results(try_((bind)(yield_, (lambda _: pure(empty["no"]))), KeyError)) == these(  #310 (line in Coconut source)
        Left(KeyError("no")))  #311 (line in Coconut source)
    assert results(try_((bind)(newIORef(0),  #313 (line in Coconut source)
        (lambda ref: atomicModifyIORef(ref, lambda x: (empty["no"] + x, ()))))  #314 (line in Coconut source)
        , KeyError)) == these(Left(KeyError("no")))  #315 (line in Coconut source)
    # an exception in another thread doesn't matter to the main one
    assert results((seqM)((seqM)(forkIO(throwIO(ValueError())), yield_), pure(1))) == these(  #317 (line in Coconut source)
        1)  #318 (line in Coconut source)


# The prelude's own abstractions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions)  #301 (line in Coconut source)


@do  #325 (line in Coconut source)
@_coconut_lazy_annotated  #326 (line in Coconut source)
async def channel() -> IO[(_coconut.typing.Tuple[int, int])]:  #326 (line in Coconut source)
    chan = await newChan  #327 (line in Coconut source)
    await forkIO((seqM)(writeChan(chan, 1), writeChan(chan, 2)))  #328 (line in Coconut source)
    x = await readChan(chan)  #329 (line in Coconut source)
    y = await readChan(chan)  #330 (line in Coconut source)
    return pure((x, y))  #331 (line in Coconut source)



@do  #334 (line in Coconut source)
@_coconut_lazy_annotated  #335 (line in Coconut source)
async def excluded(acquire: IO[T.Any], release: IO[T.Any]) -> IO[(_coconut.typing.Tuple[int, int])]:  #335 (line in Coconut source)
    """The most threads that are inside of a section at once, and how many got there."""  #336 (line in Coconut source)
    inside, most, total = (await newIORef(0), await newIORef(0), await newIORef(0))  #337 (line in Coconut source)
    enter = (bind)(atomicModifyIORef(inside, lambda n: (n + 1, n + 1)),  #338 (line in Coconut source)
        (lambda n: atomicModifyIORef(most, lambda m: (max(m, n), ()))))  #339 (line in Coconut source)
    leave = atomicModifyIORef(inside, lambda n: (n - 1, ()))  #341 (line in Coconut source)
    section = bracket_(  #342 (line in Coconut source)
        acquire,  #343 (line in Coconut source)
        release,  #344 (line in Coconut source)
        (seqM)((seqM)(enter, atomicModifyIORef(total, lambda n: (n + 1, ()))), leave))  #345 (line in Coconut source)
    other = await forkIO(section)  #347 (line in Coconut source)
    await section  #348 (line in Coconut source)
    await waitThread(other)  #349 (line in Coconut source)
    m = await readIORef(most)  #350 (line in Coconut source)
    n = await readIORef(total)  #351 (line in Coconut source)
    return pure((m, n))  #352 (line in Coconut source)



def test_prelude_abstractions() -> None:  #355 (line in Coconut source)
    assert results(channel()) == these((1, 2))  #356 (line in Coconut source)
    assert (  #357 (line in Coconut source)
        results((bind)(newQSem(1), (lambda s: excluded(waitQSem(s), signalQSem(s)))))  #358 (line in Coconut source)
        == these((1, 2)))  #359 (line in Coconut source)
    assert results((bind)(newQSemN(2),  #361 (line in Coconut source)
        (lambda s: excluded(waitQSemN(s, 2), signalQSemN(s, 2)))  #362 (line in Coconut source)
        )) == these((1, 2))  #363 (line in Coconut source)
    assert results(excluded(pure(()), pure(()))) == these((1, 2), (2, 2))  #364 (line in Coconut source)
    assert results((bind)(newMVar(()),  #365 (line in Coconut source)
        (lambda lock: excluded(takeMVar(lock), putMVar(lock, ())))  #366 (line in Coconut source)
        )) == these((1, 2))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_prelude_abstractions)  #355 (line in Coconut source)


@do  #370 (line in Coconut source)
@_coconut_lazy_annotated  #371 (line in Coconut source)
async def taken_by_killed(acquire: IO[T.Any], release: IO[T.Any]) -> IO[str]:  #371 (line in Coconut source)
    """Whether something can be acquired after a thread that wanted it too is killed."""  #372 (line in Coconut source)
    section = bracket_(acquire, release, yield_)  #373 (line in Coconut source)
    one = await forkIO(section)  #374 (line in Coconut source)
    two = await forkIO(section)  #375 (line in Coconut source)
    await killThread(one)  #376 (line in Coconut source)
    await mapM_(waitThread, [one, two])  #377 (line in Coconut source)
    await acquire  #378 (line in Coconut source)
    return pure("fine")  #379 (line in Coconut source)



@do  #382 (line in Coconut source)
@_coconut_lazy_annotated  #383 (line in Coconut source)
async def read_by_killed() -> IO[int]:  #383 (line in Coconut source)
    chan = await newChan  #384 (line in Coconut source)
    tid = await forkIO(readChan(chan))  #385 (line in Coconut source)
    await killThread(tid)  #386 (line in Coconut source)
    await writeChan(chan, 1)  #387 (line in Coconut source)
    await writeChan(chan, 2)  #388 (line in Coconut source)
    return readChan(chan)  #389 (line in Coconut source)



def test_nothing_is_lost_with_a_thread() -> None:  #392 (line in Coconut source)
    """Threads that are killed while they wait for something, or just after they get it."""  #393 (line in Coconut source)
    sem = (bind)(newQSem(1), (lambda s: taken_by_killed(waitQSem(s), signalQSem(s))))  #394 (line in Coconut source)
    sem_n = (bind)(newQSemN(1), (lambda s: taken_by_killed(waitQSemN(s, 1), signalQSemN(s, 1))))  #395 (line in Coconut source)
    assert results(sem, memtype=SequentialConsistency()) == these("fine")  #396 (line in Coconut source)
    assert results(sem_n, memtype=SequentialConsistency()) == these("fine")  #397 (line in Coconut source)
    assert results(read_by_killed()) == these(1)  #398 (line in Coconut source)
    assert results((bind)(newMVar(0),  #399 (line in Coconut source)
        (lambda var: (bind)(forkIO(modifyMVar_(var, lambda x: (seqM)(yield_, pure(x + 1)))),  #400 (line in Coconut source)
            (lambda tid: (seqM)(killThread(tid), takeMVar(var)))))  #401 (line in Coconut source)
        )) == these(0, 1)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nothing_is_lost_with_a_thread)  #392 (line in Coconut source)


def test_async() -> None:  #406 (line in Coconut source)
    one, two = ((seqM)(yield_, pure(1)), pure(2))  #407 (line in Coconut source)
    assert results(concurrently(one, two)) == these((1, 2))  #408 (line in Coconut source)
    assert results(race(one, two)) == these(Left(1), Right(2))  #409 (line in Coconut source)
    assert results(concurrently(throwIO(ValueError("a")), two)) == [  #410 (line in Coconut source)
        repr(Left(UncaughtException(ValueError("a")))),]  #411 (line in Coconut source)
    assert results(withAsync(one, wait)) == these(1)  #413 (line in Coconut source)
    assert results(withAsync((bind)(newEmptyMVar, takeMVar), cancel)) == these(())  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_async)  #406 (line in Coconut source)


def test_timeout() -> None:  #417 (line in Coconut source)
    # (delays don't take any time, so either can come first)
    assert results(timeout(1000, (seqM)(threadDelay(500), pure(5)))) == these(  #419 (line in Coconut source)
        nothing, Just(5))  #420 (line in Coconut source)
    assert results(timeout(1000, (bind)(newEmptyMVar, takeMVar))) == these(nothing)  #422 (line in Coconut source)


# How schedules are found:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout)  #417 (line in Coconut source)


if TYPE_CHECKING:  #428 (line in Coconut source)
    Step = _coconut.TypeAliasType("Step", '_coconut.typing.Callable[[T.Any, T.Any], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #428 (line in Coconut source)
else:  #428 (line in Coconut source)
    Step = _coconut_type_alias('Step', '_coconut.typing.Callable[[T.Any, T.Any], IO[T.Any]]', _coconut.globals())  #428 (line in Coconut source)


STEPS: T.Dict[str, _coconut.typing.Callable[[int], Step]] = {  #430 (line in Coconut source)
    "take": lambda _: lambda var, _: takeMVar(var),  #431 (line in Coconut source)
    "put": lambda x: lambda var, _: putMVar(var, x),  #432 (line in Coconut source)
    "read": lambda _: lambda var, _: readMVar(var),  #433 (line in Coconut source)
    "tryTake": lambda _: lambda var, _: tryTakeMVar(var),  #434 (line in Coconut source)
    "tryPut": lambda x: lambda var, _: tryPutMVar(var, x),  #435 (line in Coconut source)
    "tryRead": lambda _: lambda var, _: tryReadMVar(var),  #436 (line in Coconut source)
    "get": lambda _: lambda _var, ref: readIORef(ref),  #437 (line in Coconut source)
    "set": lambda x: lambda _var, ref: writeIORef(ref, x),  #438 (line in Coconut source)
    "modify": lambda x: lambda _var, ref: atomicModifyIORef(ref, lambda old: (old * 2 + x, old)),  #439 (line in Coconut source)
    "swap": lambda x: lambda _var, ref: atomicWriteIORef(ref, x),  #440 (line in Coconut source)
    "throw": lambda x: lambda _var, _ref: throwIO(ValueError(x)),  #441 (line in Coconut source)
    "yield": lambda _: lambda _var, _ref: yield_}  #442 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #430 (line in Coconut source)

WRAPPERS: T.Dict[str, _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]] = {  #445 (line in Coconut source)
    "": ident, "mask": mask_, "try": _coconut_complex_partial(try_, {1: ValueError}, 2, ())}  #446 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #445 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def random_program(  #450 (line in Coconut source)
    rng: random.Random,  #451 (line in Coconut source)
    lengths: (_coconut.typing.Tuple[int, int]),  #452 (line in Coconut source)
    steps: _coconut.typing.Sequence[str],  #453 (line in Coconut source)
    wrappers: _coconut.typing.Sequence[str]  #454 (line in Coconut source)
    ) -> Program[T.Any]:  #455 (line in Coconut source)
    """A program of two threads that do a few things with an MVar and two IORefs."""  #456 (line in Coconut source)
    threads = [(  #457 (line in Coconut source)
            rng.choice(wrappers), [  #459 (line in Coconut source)
                (STEPS[rng.choice(steps)](rng.randrange(1, 9)), rng.randrange(2))  #461 (line in Coconut source)
                for _ in range(rng.randrange(1, most + 1))])  #462 (line in Coconut source)
        for most in lengths]  #465 (line in Coconut source)
    kill = rng.randrange(3) == 0 and len(wrappers) > 1  #467 (line in Coconut source)

    @do  #469 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #470 (line in Coconut source)
    async def setup() -> IO[T.Any]:  #470 (line in Coconut source)
        var = await (newMVar(0) if rng.random() < 0.5 else newEmptyMVar)  #471 (line in Coconut source)
        a = await newIORef(0)  #472 (line in Coconut source)
        b = await newIORef(0)  #473 (line in Coconut source)
        done = await newEmptyMVar  #474 (line in Coconut source)
        return pure((var, (a, b), done))  #475 (line in Coconut source)


    @_coconut_tco  #477 (line in Coconut source)
    def thread(i: int, var: MVar[int], refs: (_coconut.typing.Tuple[IORef[int], IORef[int]])) -> IO[T.Any]:  #477 (line in Coconut source)
        wrapper, chosen = threads[i]  #478 (line in Coconut source)
        if TYPE_CHECKING:  #479 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(step(var, refs[at])) for [step, at] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #480 (line in Coconut source)
        else:  #479 (line in Coconut source)
            @_coconut_tco  #479 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #479 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #479 (line in Coconut source)
                if TYPE_CHECKING:  #479 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut.unmatched  #479 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut.unmatched  #479 (line in Coconut source)
                    step = _coconut.unmatched  #480 (line in Coconut source)
                    at = _coconut.unmatched  #480 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #480 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #479 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #479 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((step, at))', _coconut_match_args, _coconut_match_kwargs)  #479 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #479 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #479 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((step, at))', _coconut_match_args, _coconut_match_kwargs)  #479 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_temp_0[0]  #479 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_temp_0[1]  #479 (line in Coconut source)
                if _coconut_match_kwargs:  #479 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((step, at))', _coconut_match_args, _coconut_match_kwargs)  #479 (line in Coconut source)
                step = _coconut_match_set_name_step  #479 (line in Coconut source)
                at = _coconut_match_set_name_at  #479 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #479 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((step, at))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #479 (line in Coconut source)
                return _coconut_tail_call_of(step)(var, refs[at])  #480 (line in Coconut source)

        return _coconut_tail_call_of(try_)(WRAPPERS[wrapper](mapM(  #479 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(step(var, refs[at])) for [step, at] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), chosen))  #480 (line in Coconut source)
            , BaseException)  #481 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(thread, None, lambda: {"int": lambda: int, "MVar": lambda: MVar, "_coconut": lambda: _coconut, "IORef": lambda: IORef, "IO": lambda: IO, "T": lambda: T})  #477 (line in Coconut source)


    @do  #483 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #484 (line in Coconut source)
    async def main(state: T.Any) -> IO[T.Any]:  #484 (line in Coconut source)
        var, refs, done = state  #485 (line in Coconut source)
        tid = await forkIO((bind)(thread(0, var, refs), _coconut_partial(putMVar, done)))  #486 (line in Coconut source)
        await (killThread(tid) if kill else pure(()))  #487 (line in Coconut source)
        mine = await thread(1, var, refs)  #488 (line in Coconut source)
        other = await takeMVar(done)  #489 (line in Coconut source)
        a = await readIORef(refs[0])  #490 (line in Coconut source)
        b = await readIORef(refs[1])  #491 (line in Coconut source)
        return pure((mine, other, a, b))  #492 (line in Coconut source)


    start = setup()  #494 (line in Coconut source)
    return _coconut_tail_call_of(withSetup)(start, main)  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(random_program)  #450 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def all_results(program: Program[T.Any], memtype: MemType, limit: int) -> _coconut.typing.Optional[T.List[str]]:  #498 (line in Coconut source)
    """The results of every schedule there is, unless there are too many."""  #499 (line in Coconut source)

    @_coconut_tco  #501 (line in Coconut source)
    def explore(todo: T.Any, found: frozenset[str], n: int) -> _coconut.typing.Optional[T.List[str]]:  #501 (line in Coconut source)
        if todo is None:  #502 (line in Coconut source)
            return _coconut_tail_call_of(sorted)(found)  #503 (line in Coconut source)
        elif n == 0:  #504 (line in Coconut source)
            return None  #505 (line in Coconut source)
        prefix, rest = todo  #506 (line in Coconut source)

        def follow(_prior: T.Any, threads: T.Any, _state: T.Any, i: int) -> (_coconut.typing.Tuple[int, int]):  #508 (line in Coconut source)
            return (prefix[i] if i < len(prefix) else threads[0][0], i + 1)  #509 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(follow, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut})  #508 (line in Coconut source)


        execution = _execute(Scheduler(follow), memtype, 0, program)  #511 (line in Coconut source)
        steps = execution.trace  #512 (line in Coconut source)
        if TYPE_CHECKING:  #513 (line in Coconut source)
            _coconut_lambda_1 = (lambda tid, _coconut_lambda_arg_1: ([(tidOf(tid, decision)) for [decision, _coconut_wildcard, _coconut_wildcard] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #514 (line in Coconut source)
        else:  #513 (line in Coconut source)
            @_coconut_tco  #513 (line in Coconut source)
            @_coconut_match_params('2 tid, _coconut_match_arg_1')  #513 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #513 (line in Coconut source)
                if TYPE_CHECKING:  #513 (line in Coconut source)
                    _coconut_match_set_name_tid = _coconut.unmatched  #513 (line in Coconut source)
                    _coconut_match_set_name_decision = _coconut.unmatched  #513 (line in Coconut source)
                    tid = _coconut.unmatched  #514 (line in Coconut source)
                    decision = _coconut.unmatched  #514 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #514 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #513 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tid" not in _coconut_match_kwargs)):  #513 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (tid, (decision, _, _))', _coconut_match_args, _coconut_match_kwargs)  #513 (line in Coconut source)
                _coconut_match_set_name_tid = _coconut_match_args[0]  #513 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #513 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #513 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (tid, (decision, _, _))', _coconut_match_args, _coconut_match_kwargs)  #513 (line in Coconut source)
                _coconut_match_set_name_decision = _coconut_match_temp_1[0]  #513 (line in Coconut source)
                if _coconut_match_kwargs:  #513 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (tid, (decision, _, _))', _coconut_match_args, _coconut_match_kwargs)  #513 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #513 (line in Coconut source)
                decision = _coconut_match_set_name_decision  #513 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #513 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (tid, (decision, _, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #513 (line in Coconut source)
                return _coconut_tail_call_of(tidOf)(tid, decision)  #514 (line in Coconut source)

        chosen = [  #513 (line in Coconut source)
            *scan((((lambda tid, _coconut_lambda_arg_1: ([(tidOf(tid, decision)) for [decision, _coconut_wildcard, _coconut_wildcard] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), steps, 0),  #514 (line in Coconut source)
            ][1:]  #515 (line in Coconut source)
        new = [  #516 (line in Coconut source)
            (*chosen[:i], tid)  #517 (line in Coconut source)
            for i in range(len(prefix), len(steps))  #518 (line in Coconut source)
            for tid, _ in steps[i][1]]  #519 (line in Coconut source)
        return _coconut_tail_call_of(explore)(  #521 (line in Coconut source)
            reduce(lambda others, path: (path, others), new, rest),  #522 (line in Coconut source)
            found | {repr(execution.result)},  #523 (line in Coconut source)
            n - 1)  #524 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(explore, None, lambda: {"T": lambda: T, "frozenset": lambda: frozenset, "str": lambda: str, "int": lambda: int, "_coconut": lambda: _coconut})  #501 (line in Coconut source)


    return _coconut_tail_call_of(explore)(((), None), frozenset(), limit)  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_results)  #498 (line in Coconut source)


@pytest.mark.parametrize(  #530 (line in Coconut source)
    "lengths, steps, wrappers, memtype", [(  #531 (line in Coconut source)
            (3, 3),  #534 (line in Coconut source)
            ["take", "put", "read", "tryTake", "tryPut", "tryRead"],  #535 (line in Coconut source)
            ["",],  #536 (line in Coconut source)
            SequentialConsistency()),  #537 (line in Coconut source)
        ((1, 1), ["get", "set", "set", "modify", "swap"], ["",], TotalStoreOrder()),  #539 (line in Coconut source)
        ((1, 1), ["get", "set", "set", "tryPut"], ["",], PartialStoreOrder()), (  #540 (line in Coconut source)
            (3, 3),  #542 (line in Coconut source)
            ["take", "put", "get", "set", "throw", "yield"],  #543 (line in Coconut source)
            ["", "mask", "try"],  #544 (line in Coconut source)
            SequentialConsistency())])  #545 (line in Coconut source)
@_coconut_lazy_annotated  #549 (line in Coconut source)
def test_no_result_is_missed(  #549 (line in Coconut source)
    lengths: (_coconut.typing.Tuple[int, int]),  #550 (line in Coconut source)
    steps: T.List[str],  #551 (line in Coconut source)
    wrappers: T.List[str],  #552 (line in Coconut source)
    memtype: MemType  #553 (line in Coconut source)
    ) -> None:  #554 (line in Coconut source)
    """What's found is what every single schedule gives, with far fewer of them."""  #555 (line in Coconut source)
    programs = [  #556 (line in Coconut source)
        random_program(random.Random(seed), lengths, steps, wrappers)  #557 (line in Coconut source)
        for seed in range(8)]  #558 (line in Coconut source)
    every = [all_results(program, memtype, 500) for program in programs]  #560 (line in Coconut source)
    found = [results(program, systematically(noBounds), memtype) for program in programs]  #561 (line in Coconut source)
    assert sum((1 for xs in every if xs is not None)) >= 2  #562 (line in Coconut source)
    assert (  #563 (line in Coconut source)
        [(xs, ys) for xs, ys in zip(every, found) if xs is not None and xs != ys] == [])  #564 (line in Coconut source)



def test_schedules_are_few() -> None:  #568 (line in Coconut source)
    # threads that have nothing to do with each other only need one order, except
    # that each could still not have started when the main thread ends
    apart = (seqM)(mapM(lambda i: (bind)(newMVar(i),  #571 (line in Coconut source)
        (lambda var: forkIO(  #572 (line in Coconut source)
            (seqM)(modifyMVar_(var, lambda x: pure(x + 1)), modifyMVar_(var, lambda x: pure(x * 2))))))  #573 (line in Coconut source)
        , range(4)), pure(0))  #575 (line in Coconut source)
    assert len(unIO(runSCT(defaultWay, defaultMemType, apart))) == 5  #576 (line in Coconut source)
    assert len(unIO(runSCT(defaultWay, SequentialConsistency(), lost_update()))) < 10  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_schedules_are_few)  #568 (line in Coconut source)


def test_bounds() -> None:  #580 (line in Coconut source)
    # a bug that takes an interruption to find
    way = lambda bound: systematically(Bounds(bound, None))  #582 (line in Coconut source)
    assert results(lost_update(), way(0), SequentialConsistency()) == these(2)  #583 (line in Coconut source)
    assert results(lost_update(), way(1), SequentialConsistency()) == these(1, 2)  #584 (line in Coconut source)

    @do  #586 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "int": lambda: not TYPE_CHECKING and int})  #587 (line in Coconut source)
    async def spinning() -> IO[int]:  #587 (line in Coconut source)
        flag = await newIORef(False)  #588 (line in Coconut source)
        await forkIO(atomicWriteIORef(flag, True))  #589 (line in Coconut source)
        await until(flag)  #590 (line in Coconut source)
        return pure(1)  #591 (line in Coconut source)


    @_coconut_tco  #593 (line in Coconut source)
    def until(flag: IORef[bool]) -> IO[T.Any]:  #593 (line in Coconut source)
        return _coconut_tail_call_of((bind))(readIORef(flag),  #594 (line in Coconut source)
            (lambda ready: pure(()) if ready else (seqM)(yield_, until(flag))))  #595 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(until, None, lambda: {"IORef": lambda: IORef, "bool": lambda: bool, "IO": lambda: IO, "T": lambda: T})  #593 (line in Coconut source)


    assert results(spinning(), systematically(Bounds(None, 3))) == these(1)  #598 (line in Coconut source)
    aborting = Settings(lengthBound=20, showAborts=True, way=systematically(noBounds))  #599 (line in Coconut source)
    spun = unIO(resultsSetWithSettings(aborting, spinning()))  #600 (line in Coconut source)
    assert Left(Abort()) in spun and Right(1) in spun  #601 (line in Coconut source)
    assert (  #602 (line in Coconut source)
        unIO(resultsSetWithSettings(aborting._replace(showAborts=False), spinning()))  #603 (line in Coconut source)
        == [Right(1),])  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bounds)  #580 (line in Coconut source)


@pytest.mark.parametrize("way", [randomly(mkStdGen(3), 60), uniformly(mkStdGen(3), 60)])  #608 (line in Coconut source)
@_coconut_lazy_annotated  #609 (line in Coconut source)
def test_random_schedules(way: Way) -> None:  #609 (line in Coconut source)
    assert results(two_writers(), way) == these(1, 2)  #610 (line in Coconut source)
    assert len(unIO(runSCT(way, defaultMemType, two_writers()))) == 60  #611 (line in Coconut source)
    # (the same generator gives the same schedules)
    assert unIO(runSCT(way, defaultMemType, two_writers())) == unIO(  #613 (line in Coconut source)
        runSCT(way, defaultMemType, two_writers()))  #614 (line in Coconut source)



def test_settings() -> None:  #618 (line in Coconut source)
    @_coconut_tco  #619 (line in Coconut source)
    def found(**settings: T.Any) -> T.List[T.Any]:  #619 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(runSCTWithSettings(Settings(**settings), two_writers()))  #620 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"T": lambda: T})  #619 (line in Coconut source)


    assert len(found()) > 2  #622 (line in Coconut source)
    assert sorted((x.x for x, _ in found(equality=(_coconut.operator.eq)))) == [1, 2]  #623 (line in Coconut source)
    assert [x.x for x, _ in found(earlyExit=(_coconut_complex_partial(_coconut.operator.eq, {1: Right(1)}, 2, ())))][-1] == 1  #624 (line in Coconut source)
    assert {trace for _, trace in found(discard=const(DiscardTrace()))} == {()}  #625 (line in Coconut source)
    assert found(discard=const(DiscardResultAndTrace())) == []  #626 (line in Coconut source)
    said: T.List[str] = []  #627 (line in Coconut source)
    printed = lambda message: IO(lambda: said.append(message))  # NOQA (what the test looks at)  #628 (line in Coconut source)
    simple = found(simplify=True, equality=(_coconut.operator.eq), debugPrint=printed, debugShow=str)  #629 (line in Coconut source)
    assert [(x.x, showTrace(trace)) for x, trace in simple] == [  #630 (line in Coconut source)
        (1, "S0----S1--S0--"), (2, "S0----S2--S0--")]  #631 (line in Coconut source)
    assert len(said) == 2 and "Simplifying new result '1'" in said[0]  #633 (line in Coconut source)
    # with safeIO, the other actions of IO can be in any order
    busy = (seqM)(forkIO(IO(lambda: 1)), IO(lambda: 2))  #635 (line in Coconut source)
    counts = [  #636 (line in Coconut source)
        len(unIO(runSCTWithSettings(Settings(safeIO=safe), busy)))  #637 (line in Coconut source)
        for safe in (False, True)]  #638 (line in Coconut source)
    assert counts[1] < counts[0], TYPE_CHECKING or _coconut_assert_msg('counts[1] < counts[0]', 'counts[1]', counts[1], 'counts[0]', counts[0])  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_settings)  #618 (line in Coconut source)


def test_lenses() -> None:  #643 (line in Coconut source)
    values: T.List[(_coconut.typing.Tuple[T.Any, T.Any])] = [  #644 (line in Coconut source)
        (lway, systematically(noBounds)),  #645 (line in Coconut source)
        (llengthBound, 3),  #646 (line in Coconut source)
        (lmemtype, SequentialConsistency()),  #647 (line in Coconut source)
        (ldiscard, const(None)),  #648 (line in Coconut source)
        (ldebugShow, str),  #649 (line in Coconut source)
        (ldebugPrint, print),  #650 (line in Coconut source)
        (ldebugFatal, True),  #651 (line in Coconut source)
        (learlyExit, const(True)),  #652 (line in Coconut source)
        (lequality, (_coconut.operator.eq)),  #653 (line in Coconut source)
        (lsimplify, True),  #654 (line in Coconut source)
        (lsafeIO, True),  #655 (line in Coconut source)
        (lshowAborts, True)]  #656 (line in Coconut source)
    assert all((view(l, set(l, x, defaultSettings)) is x for l, x in values))  #658 (line in Coconut source)
    assert set(lsimplify, True, defaultSettings) == Settings(simplify=True)  #659 (line in Coconut source)
    assert fromWayAndMemType(defaultWay, defaultMemType) == defaultSettings  #660 (line in Coconut source)
    assert defaultBounds == Bounds(defaultPreemptionBound, defaultFairBound)  #661 (line in Coconut source)
    assert repr(defaultWay).startswith("Systematic")  #662 (line in Coconut source)


# Running once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lenses)  #643 (line in Coconut source)


def test_running_once() -> None:  #668 (line in Coconut source)
    @_coconut_tco  #669 (line in Coconut source)
    def ran(  #669 (line in Coconut source)
        sched: Scheduler[T.Any],  #670 (line in Coconut source)
        state: T.Any,  #671 (line in Coconut source)
        program: T.Any=two_writers()  #672 (line in Coconut source)
        ) -> T.Any:  #673 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(runConcurrent(sched, defaultMemType, state, program))  #674 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ran, None,  #669 (line in Coconut source)
        lambda: {"Scheduler": lambda: Scheduler, "T": lambda: T})  #670 (line in Coconut source)


    assert ran(roundRobinSched(), ())[0] == Right(1)  #676 (line in Coconut source)
    assert ran(roundRobinSchedNP(), ())[0] == Right(1)  #677 (line in Coconut source)
    seeds = list(range(30))  #678 (line in Coconut source)
    assert {ran(randomSched(), mkStdGen(n))[0].x for n in seeds} == {1, 2}  #679 (line in Coconut source)
    assert {ran(randomSchedNP(), mkStdGen(n))[0].x for n in seeds} == {1, 2}  #680 (line in Coconut source)
    last = Scheduler(lambda _prior, threads, _cstate, n: (threads[-1][0], n + 1))  #681 (line in Coconut source)
    result, n, trace = ran(last, 0)  #682 (line in Coconut source)
    assert (result, len(trace)) == (Right(1), n)  #683 (line in Coconut source)
    assert "P" in showTrace(trace)  #684 (line in Coconut source)
    assert "P" not in showTrace(ran(makeNonPreemptive(last), 0)[2])  #685 (line in Coconut source)
    assert ran(Scheduler(lambda _prior, _threads, _cstate, s: (None, s)), ())[0] == Left(  #686 (line in Coconut source)
        Abort())  #687 (line in Coconut source)
    assert showTrace(()) == "<trace discarded>"  #689 (line in Coconut source)
    lifted = ran(roundRobinSched(), (), (bind)(IO(lambda: 7), (lambda x: pure(x + 1))))  #690 (line in Coconut source)
    assert lifted[0] == Right(8)  #691 (line in Coconut source)
    assert [action for _, _, action in lifted[2]][0] == LiftIO()  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_running_once)  #668 (line in Coconut source)


def test_setup_and_teardown() -> None:  #695 (line in Coconut source)
    program = withSetup(  #696 (line in Coconut source)
        newMVar(0),  #697 (line in Coconut source)
        lambda var: (seqM)(forkIO(modifyMVar_(var, lambda x: pure(x + 1))), readMVar(var)))  #698 (line in Coconut source)
    assert results(program) == these(0, 1)  #700 (line in Coconut source)
    ended = withTeardown(  #701 (line in Coconut source)
        lambda var, result: tryReadMVar(var).__fmap__(lambda x: (result, x)), program)  #702 (line in Coconut source)
    assert (Right(0), Just(0)) in [x.x for x in unIO(resultsSet(defaultWay, defaultMemType, ended))] or (  #704 (line in Coconut source)
        (Right(0), Just(1))  #705 (line in Coconut source)
        in [x.x for x in unIO(resultsSet(defaultWay, defaultMemType, ended))])  #706 (line in Coconut source)
    stuck = withSetupAndTeardown(  #708 (line in Coconut source)
        newEmptyMVar,  #709 (line in Coconut source)
        lambda var, result: tryReadMVar(var).__fmap__(lambda x: (result, x)),  #710 (line in Coconut source)
        takeMVar)  #711 (line in Coconut source)
    assert results(stuck) == these((Left(Deadlock()), nothing))  #713 (line in Coconut source)
    assert results(withSetup(throwIO(ValueError("setup")), pure)) == [  #714 (line in Coconut source)
        repr(Left(UncaughtException(ValueError("setup")))),]  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_setup_and_teardown)  #695 (line in Coconut source)


def test_invariants() -> None:  #719 (line in Coconut source)
    @_coconut_tco  #720 (line in Coconut source)
    def positive(ref: IORef[int]) -> Invariant[T.Any]:  #720 (line in Coconut source)
        return _coconut_tail_call_of((bind))(inspectIORef(ref), (lambda x: throwIO(ValueError(x)) if x < 0 else pure(())))  #721 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(positive, None, lambda: {"IORef": lambda: IORef, "int": lambda: int, "Invariant": lambda: Invariant, "T": lambda: T})  #720 (line in Coconut source)


    @do  #723 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "IORef": lambda: not TYPE_CHECKING and IORef, "int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #724 (line in Coconut source)
    async def program(change: _coconut.typing.Callable[[IORef[int]], IO[T.Any]]) -> IO[int]:  #724 (line in Coconut source)
        ref = await newIORef(0)  #725 (line in Coconut source)
        await registerInvariant(positive(ref))  #726 (line in Coconut source)
        await forkIO(change(ref))  #727 (line in Coconut source)
        return readIORef(ref)  #728 (line in Coconut source)


    fine = program(lambda ref: atomicWriteIORef(ref, 1))  #730 (line in Coconut source)
    broken = program(lambda ref: atomicWriteIORef(ref, -1))  #731 (line in Coconut source)
    assert results(fine) == these(0, 1)  #732 (line in Coconut source)
    assert repr(Left(InvariantFailure(ValueError(-1)))) in results(broken)  #733 (line in Coconut source)
    assert unIO(fine) in (0, 1)  #734 (line in Coconut source)
    seen = (bind)(newMVar(1), (lambda var: (bind)(newTVarIO(2),  #735 (line in Coconut source)
        (lambda tvar: (bind)(inspectMVar(var),  #736 (line in Coconut source)
            (lambda x: inspectTVar(tvar).__fmap__(lambda y: (x, y))))))))  #737 (line in Coconut source)
    assert results(seen) == these((Just(1), 2))  #740 (line in Coconut source)


# Predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_invariants)  #719 (line in Coconut source)


def test_predicates() -> None:  #746 (line in Coconut source)
    def passes(  #747 (line in Coconut source)
        pred: ProPredicate[T.Any, T.Any],  #748 (line in Coconut source)
        *programs: Program[T.Any]  #749 (line in Coconut source)
        ) -> T.List[bool]:  #750 (line in Coconut source)
        return [bool(unIO(runTest(pred, program))) for program in programs]  #751 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(passes, None,  #747 (line in Coconut source)
        lambda: {"ProPredicate": lambda: ProPredicate, "T": lambda: T,  #748 (line in Coconut source)
        "Program": lambda: Program,  #749 (line in Coconut source)
        "bool": lambda: bool})  #750 (line in Coconut source)


    fails = throwIO(ValueError("x"))  #753 (line in Coconut source)
    programs = (pure(1), two_writers(), lock_order(), fails)  #754 (line in Coconut source)
    assert passes(successful, *programs) == [True, True, False, False]  #755 (line in Coconut source)
    assert passes(alwaysSame, *programs) == [True, False, False, False]  #756 (line in Coconut source)
    assert passes(notAlwaysSame, *programs) == [False, True, False, False]  #757 (line in Coconut source)
    assert passes(alwaysSameOn(const(0)), *programs) == [True, True, False, False]  #758 (line in Coconut source)
    assert passes(alwaysSameBy(lambda x, y: x > 0 and y > 0), *programs) == [  #759 (line in Coconut source)
        True,  #760 (line in Coconut source)
        True,  #761 (line in Coconut source)
        False,  #762 (line in Coconut source)
        False]  #763 (line in Coconut source)
    assert passes(notAlwaysSameOn(lambda x: x % 2), *programs) == [False, True, False, False]  #765 (line in Coconut source)
    assert passes(notAlwaysSameBy(const(True)), *programs) == [  #766 (line in Coconut source)
        False,  #767 (line in Coconut source)
        False,  #768 (line in Coconut source)
        False,  #769 (line in Coconut source)
        False]  #770 (line in Coconut source)
    assert passes(deadlocksNever, *programs) == [True, True, False, True]  #772 (line in Coconut source)
    assert passes(deadlocksSometimes, *programs) == [False, False, True, False]  #773 (line in Coconut source)
    assert passes(deadlocksAlways, (bind)(newEmptyMVar, takeMVar), lock_order()) == [  #774 (line in Coconut source)
        True,  #775 (line in Coconut source)
        False]  #776 (line in Coconut source)
    assert passes(exceptionsNever, *programs) == [True, True, True, False]  #778 (line in Coconut source)
    assert passes(exceptionsSometimes, *programs) == [False, False, False, True]  #779 (line in Coconut source)
    assert passes(exceptionsAlways, *programs) == [False, False, False, True]  #780 (line in Coconut source)
    assert passes(abortsNever, *programs) == [True,] * 4  #781 (line in Coconut source)
    assert passes(abortsSometimes, *programs) == [False,] * 4  #782 (line in Coconut source)
    assert passes(abortsAlways, *programs) == [False,] * 4  #783 (line in Coconut source)
    assert passes(gives_([1, 2]), *programs) == [False, True, False, False]  #784 (line in Coconut source)
    assert passes(gives([Left(Deadlock()), Right(5)]), *programs) == [  #785 (line in Coconut source)
        False,  #786 (line in Coconut source)
        False,  #787 (line in Coconut source)
        True,  #788 (line in Coconut source)
        False]  #789 (line in Coconut source)
    assert passes(gives([Left(UncaughtException(ValueError("x"))),]), *programs) == [  #791 (line in Coconut source)
        False, False, False, True]  #792 (line in Coconut source)
    assert passes(alwaysTrue(_coconut_complex_partial(_coconut.operator.eq, {1: Right(1)}, 2, ())), *programs) == [True, False, False, False]  #794 (line in Coconut source)
    assert passes(somewhereTrue(_coconut_complex_partial(_coconut.operator.eq, {1: Right(1)}, 2, ())), *programs) == [True, True, False, False]  #795 (line in Coconut source)
    assert passes(alwaysNothing(const(nothing)), *programs) == [True,] * 4  #796 (line in Coconut source)
    assert passes(somewhereNothing(Just), *programs) == [False,] * 4  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_predicates)  #746 (line in Coconut source)


def test_condition_predicates() -> None:  #800 (line in Coconut source)
    conditions = [  #801 (line in Coconut source)
        Abort(),  #802 (line in Coconut source)
        Deadlock(),  #803 (line in Coconut source)
        UncaughtException(ValueError()),  #804 (line in Coconut source)
        InvariantFailure(ValueError())]  #805 (line in Coconut source)
    tests = [isAbort, isDeadlock, isUncaughtException, isInvariantFailure]  #807 (line in Coconut source)
    assert [[test(c) for c in conditions] for test in tests] == [  #808 (line in Coconut source)
        [i == j for j in range(4)] for i in range(4)]  #809 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_condition_predicates)  #800 (line in Coconut source)


def test_results_of_tests() -> None:  #813 (line in Coconut source)
    result = unIO(runTest(representative(alwaysTrue(_coconut_complex_partial(_coconut.operator.eq, {1: Right(3)}, 2, ()))), two_writers()))  #814 (line in Coconut source)
    assert not result.passed  #815 (line in Coconut source)
    assert [(x.x, showTrace(trace)) for x, trace in result.failures] == [  #816 (line in Coconut source)
        (1, "S0----S1--S0--"), (2, "S0----S2--S0--")]  #817 (line in Coconut source)
    assert result.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))).__toList__() == [2, 3]  #819 (line in Coconut source)
    assert unIO(runTestWay(defaultWay, defaultMemType, gives_([1, 2, 3]), two_writers())).failureMsg == (  #820 (line in Coconut source)
        "Expected: Right 3")  #821 (line in Coconut source)
    assert defaultPass().passed and not defaultFail([]).passed  #823 (line in Coconut source)
    changed = alwaysSame.__dimap__(const(1), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #824 (line in Coconut source)
    assert unIO(runTest(changed, two_writers())).passed  #825 (line in Coconut source)
    assert (isinstance)(alwaysSame.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), ProPredicate)  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_results_of_tests)  #813 (line in Coconut source)


def test_printing(capsys: pytest.CaptureFixture[str]) -> None:  #829 (line in Coconut source)
    assert not unIO(autocheck(two_writers()))  #830 (line in Coconut source)
    assert capsys.readouterr().out == "\n".join([  #831 (line in Coconut source)
        "[pass] Successful",  #832 (line in Coconut source)
        "[fail] Deterministic",  #833 (line in Coconut source)
        "    1 S0----S1--S0--",  #834 (line in Coconut source)
        "",  #835 (line in Coconut source)
        "    2 S0----S2--S0--",  #836 (line in Coconut source)
        ""])  #837 (line in Coconut source)
    assert unIO(dejafu("both", gives_([1, 2]), two_writers()))  #839 (line in Coconut source)
    assert not unIO(  #840 (line in Coconut source)
        dejafus([("a", successful), ("b", deadlocksSometimes)], lost_update()))  #841 (line in Coconut source)
    shown = capsys.readouterr().out  #843 (line in Coconut source)
    assert (  #844 (line in Coconut source)
        shown.startswith("[pass] both\n[pass] a\n[fail] b\n    ") and "    ..." in shown)  #845 (line in Coconut source)
    assert not unIO(dejafu("stuck", successful, lock_order()))  #847 (line in Coconut source)
    assert "    [deadlock] S0" in capsys.readouterr().out  #848 (line in Coconut source)
    way = randomly(mkStdGen(0), 5)  #849 (line in Coconut source)
    fine = pure(1)  #850 (line in Coconut source)
    assert all(map(unIO, [  #851 (line in Coconut source)
        autocheckWay(way, defaultMemType, fine),  #852 (line in Coconut source)
        autocheckWithSettings(defaultSettings, fine),  #853 (line in Coconut source)
        dejafuWay(way, defaultMemType, "x", successful, fine),  #854 (line in Coconut source)
        dejafuWithSettings(defaultSettings, "x", successful, fine),  #855 (line in Coconut source)
        dejafusWay(way, defaultMemType, [("x", successful),], fine),  #856 (line in Coconut source)
        dejafusWithSettings(defaultSettings, [("x", successful),], fine),  #857 (line in Coconut source)
        runTestWithSettings(defaultSettings, successful, fine).__fmap__(bool)]))  #858 (line in Coconut source)


# Refinement:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_printing)  #829 (line in Coconut source)


@_coconut_tco  #865 (line in Coconut source)
def interfere(var: MVar[int], x: Maybe[int]) -> IO[T.Any]:  #865 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(tryTakeMVar(var), mapM_(_coconut_partial(tryPutMVar, var), x))  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interfere)  #865 (line in Coconut source)


@_coconut_tco  #869 (line in Coconut source)
def sig(expression: _coconut.typing.Callable[[MVar[int]], IO[T.Any]]) -> Sig:  #869 (line in Coconut source)
    return _coconut_tail_call_of(Sig)(  #870 (line in Coconut source)
        initialise=_coconut_partial(maybe, newEmptyMVar, newMVar),  #871 (line in Coconut source)
        observe=lambda var, _: tryReadMVar(var),  #872 (line in Coconut source)
        interfere=interfere,  #873 (line in Coconut source)
        expression=expression)  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sig)  #869 (line in Coconut source)


@_coconut_tco  #878 (line in Coconut source)
def adding(expression: _coconut.typing.Callable[[MVar[int]], IO[T.Any]]) -> Sig:  #878 (line in Coconut source)
    return _coconut_tail_call_of(Sig)(  #879 (line in Coconut source)
        initialise=newMVar,  #880 (line in Coconut source)
        observe=lambda var, _: readMVar(var),  #881 (line in Coconut source)
        interfere=lambda var, x: modifyMVar_(var, const(pure(x))),  #882 (line in Coconut source)
        expression=expression)  #883 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adding)  #878 (line in Coconut source)


@_coconut_tco  #887 (line in Coconut source)
def plus(n: int) -> T.Any:  #887 (line in Coconut source)
    add = lambda k: adding(  #888 (line in Coconut source)
        lambda var: modifyMVar_(var, lambda x: pure(x + k)))  #889 (line in Coconut source)
    return _coconut_tail_call_of((equivalentTo))(add(n), add(1))  #891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plus)  #887 (line in Coconut source)


def test_refinement(capsys: pytest.CaptureFixture[str]) -> None:  #894 (line in Coconut source)
    reading = sig(readMVar)  #895 (line in Coconut source)
    replacing = sig(lambda var: (bind)(takeMVar(var), _coconut_partial(putMVar, var)))  #896 (line in Coconut source)
    assert unIO(check((strictlyRefines)(reading, replacing)))  #897 (line in Coconut source)
    assert unIO(check((refines)(reading, replacing)))  #898 (line in Coconut source)
    assert not unIO(check((strictlyRefines)(reading, reading)))  #899 (line in Coconut source)
    assert unIO(check((equivalentTo)(reading, reading)))  #900 (line in Coconut source)
    assert unIO(check(expectFailure((equivalentTo)(reading, replacing))))  #901 (line in Coconut source)
    capsys.readouterr()  #902 (line in Coconut source)
    assert not unIO(check((refines)(replacing, reading)))  #903 (line in Coconut source)
    assert capsys.readouterr().out == "\n".join([  #904 (line in Coconut source)
        "*** Failure: (seed Just 0)",  #905 (line in Coconut source)
        "    left:  [(Nothing,Just 0),(Just Deadlock,Just 0)]",  #906 (line in Coconut source)
        "    right: [(Nothing,Just 0)]",  #907 (line in Coconut source)
        ""])  #908 (line in Coconut source)
    failed = unIO(check_(expectFailure((refines)(reading, replacing))))  #910 (line in Coconut source)
    assert failed == Just(NoExpectedFailure())  #911 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_refinement)  #894 (line in Coconut source)


def test_refinement_of_functions() -> None:  #914 (line in Coconut source)
    @_coconut_tco  #915 (line in Coconut source)
    def same(_a: bool, _b: bool) -> T.Any:  #915 (line in Coconut source)
        return _coconut_tail_call_of((equivalentTo))(sig(readMVar), sig(readMVar))  #915 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"bool": lambda: bool, "T": lambda: T})  #915 (line in Coconut source)


    assert unIO(checkFor(2, 1, lambda x: plus(x + 1))) == nothing  #916 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(checkFor(2, 5, plus))  #917 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #918 (line in Coconut source)
    if TYPE_CHECKING:  #918 (line in Coconut source)
        _coconut_match_set_name_seed = _coconut.unmatched  #918 (line in Coconut source)
        _coconut_match_set_name_args = _coconut.unmatched  #918 (line in Coconut source)
        seed = _coconut.unmatched  #918 (line in Coconut source)
        args = _coconut.unmatched  #918 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #918 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #918 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #918 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #918 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_3, CounterExample if TYPE_CHECKING or _coconut_type(CounterExample) is _coconut_type else _coconut_checkable(CounterExample)):  #918 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, CounterExample, 'CounterExample', 4)  # type: _coconut_matched_fields  #918 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #918 (line in Coconut source)
                    _coconut_match_set_name_seed = _coconut_match_temp_4[0]  #918 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_4[1]  #918 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #918 (line in Coconut source)
    if _coconut_case_match_check_0:  #918 (line in Coconut source)
        seed = _coconut_match_set_name_seed  #918 (line in Coconut source)
        args = _coconut_match_set_name_args  #918 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #918 (line in Coconut source)
        assert (seed, args) == (0, ["0",])  #919 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #920 (line in Coconut source)
        assert False  #921 (line in Coconut source)
    # (the values are 0, 1, and -1, and only 1 is right)
    wrong: T.List[T.Any] = unIO(counterExamples(1, 3, plus))  #923 (line in Coconut source)
    assert [ce.failingArgs for ce in wrong] in (  #924 (line in Coconut source)
        [["0",], ["-1",]], [["-1",], ["0",]])  #925 (line in Coconut source)
    assert unIO(checkFor(2, 2, same)) == nothing  #927 (line in Coconut source)


# HUnit and Tasty:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_refinement_of_functions)  #914 (line in Coconut source)


def test_hunit(capsys: pytest.CaptureFixture[str]) -> None:  #933 (line in Coconut source)
    counts = unIO(runTestTT(HUnitDejaFu.testAuto(two_writers())))  #934 (line in Coconut source)
    assert (counts.cases, counts.failures) == (3, 1)  #935 (line in Coconut source)
    way = randomly(mkStdGen(0), 5)  #936 (line in Coconut source)
    fine = pure(1)  #937 (line in Coconut source)
    tests = [  #938 (line in Coconut source)
        HUnitDejaFu.testAutoWay(way, defaultMemType, fine),  #939 (line in Coconut source)
        HUnitDejaFu.testAutoWithSettings(defaultSettings, fine),  #940 (line in Coconut source)
        HUnitDejaFu.testDejafu("x", successful, fine),  #941 (line in Coconut source)
        HUnitDejaFu.testDejafuWay(way, defaultMemType, "x", successful, fine),  #942 (line in Coconut source)
        HUnitDejaFu.testDejafuWithSettings(defaultSettings, "x", successful, fine),  #943 (line in Coconut source)
        HUnitDejaFu.testDejafus([("x", successful),], fine),  #944 (line in Coconut source)
        HUnitDejaFu.testDejafusWay(way, defaultMemType, [("x", successful),], fine),  #945 (line in Coconut source)
        HUnitDejaFu.testProperty("same", (equivalentTo)(sig(readMVar), sig(readMVar)))]  #946 (line in Coconut source)
    assert [unIO(runTestTT(test)).failures for test in tests] == [0,] * 8  #948 (line in Coconut source)
    assert unIO(runTestTT(HUnitDejaFu.testPropertyFor(1, 1, "plus", plus))).failures == 1  #949 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hunit)  #933 (line in Coconut source)


def test_tasty(  #952 (line in Coconut source)
    capsys: pytest.CaptureFixture[str],  #953 (line in Coconut source)
    monkeypatch: pytest.MonkeyPatch  #954 (line in Coconut source)
    ) -> None:  #955 (line in Coconut source)
    def ran(*args: str) -> (_coconut.typing.Tuple[T.Any, str]):  #956 (line in Coconut source)
        monkeypatch.setattr("sys.argv", ["tests", "--color=never", *args])  #957 (line in Coconut source)
        code = raised(lambda: unIO(Tasty.defaultMain(tests)))  #958 (line in Coconut source)
        return (T.cast(T.Any, code).code, capsys.readouterr().out)  #959 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ran, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "T": lambda: T})  #956 (line in Coconut source)


    way = randomly(mkStdGen(0), 5)  #961 (line in Coconut source)
    fine = pure(1)  #962 (line in Coconut source)
    tests = Tasty.testGroup("all", [  #963 (line in Coconut source)
        TastyDejaFu.testProgram("program", (bind)(store_buffering(),  #964 (line in Coconut source)
            (lambda x: throwIO(ValueError("weak")) if x == (0, 0) else pure(())))),  #965 (line in Coconut source)
        TastyDejaFu.testAuto("auto", fine),  #967 (line in Coconut source)
        TastyDejaFu.testAutoWay(way, defaultMemType, "way", fine),  #968 (line in Coconut source)
        TastyDejaFu.testDejafu("one", successful, fine),  #969 (line in Coconut source)
        TastyDejaFu.testDejafuWay(way, defaultMemType, "one", successful, fine),  #970 (line in Coconut source)
        TastyDejaFu.testDejafus("some", [("one", successful),], fine),  #971 (line in Coconut source)
        TastyDejaFu.testDejafusWay(  #972 (line in Coconut source)
            way, defaultMemType, "some", [("one", successful),], fine),  #973 (line in Coconut source)
        TastyDejaFu.testProperty("same", (equivalentTo)(sig(readMVar), sig(readMVar))),  #975 (line in Coconut source)
        TastyDejaFu.testPropertyFor(1, 1, "plus", expectFailure(plus(2)))])  #976 (line in Coconut source)
    code, out = ran()  #978 (line in Coconut source)
    assert "[weak] S0" in out and "1 out of" in out  #979 (line in Coconut source)
    assert ran("--memory-model=sc")[1].splitlines()[-1].startswith("All ")  #980 (line in Coconut source)
    assert "Unrecognised" in out or ran("--way=randomly")[1]  #981 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tasty)  #952 (line in Coconut source)
