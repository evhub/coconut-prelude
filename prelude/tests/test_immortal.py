#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5411dcab

# Compiled with Coconut version 3.4.0-post_dev121
# This file was compiled from ../../prelude-source/tests/test_immortal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Control.Immortal and Control.Concurrent.STM.Delay, mostly those of their packages."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev121', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.base.classes import liftIO  #3 (line in Coconut source)
from prelude.base.classes import pure  #3 (line in Coconut source)
from prelude.base.do_notation import do  #4 (line in Coconut source)
from prelude.base.io import IO  #5 (line in Coconut source)
from prelude.base.io import unIO  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.types import Unit  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #7 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #7 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #8 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #8 (line in Coconut source)
from prelude.Control.Concurrent.STM import orElse  #8 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #8 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #8 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #8 (line in Coconut source)
from prelude.Control.Concurrent.STM.Delay import cancelDelay  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM.Delay import newDelay  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM.Delay import tryWaitDelayIO  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM.Delay import updateDelay  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM.Delay import waitDelay  #11 (line in Coconut source)
from prelude.Control.Exception import ErrorCall  #14 (line in Coconut source)
from prelude.Control.Exception import throwIO  #14 (line in Coconut source)
from prelude.Control.Monad import replicateM  #15 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #16 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #16 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #16 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #17 (line in Coconut source)
from prelude.Control.Monad.STM import check  #17 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #18 (line in Coconut source)
from prelude.Data.IORef import newIORef  #18 (line in Coconut source)
from prelude.Data.IORef import readIORef  #18 (line in Coconut source)
from prelude.System.Timeout import timeout  #19 (line in Coconut source)
import prelude.Control.Immortal as Immortal  #20 (line in Coconut source)

SOON = 30000  #22 (line in Coconut source)
#: long enough for anything to have happened, if nothing goes wrong
LONG = 20000000  #24 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def becomes(tvar, value):  #27 (line in Coconut source)
    """Waits until a TVar has some value, for as long as it takes, up to a limit."""  #28 (line in Coconut source)
    return _coconut_tail_call_of(timeout)(LONG, atomically(readTVar(tvar).__bind__(lambda x: check(x == value))))  #29 (line in Coconut source)



@do  #32 (line in Coconut source)
@_coconut_lazy_annotated  #33 (line in Coconut source)
async def _kept_true(tvar) -> STM[Unit]:  #33 (line in Coconut source)
    value = await readTVar(tvar)  #34 (line in Coconut source)
    await check(not value)  #35 (line in Coconut source)
    return writeTVar(tvar, True)  #36 (line in Coconut source)



@_coconut_tco  #39 (line in Coconut source)
def keep_true(tvar):  #39 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_kept_true(tvar))  #39 (line in Coconut source)



def test_it_goes_on():  #42 (line in Coconut source)
    @do  #43 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #44 (line in Coconut source)
    async def program() -> IO:  #44 (line in Coconut source)
        tvar = await newTVarIO(False)  #45 (line in Coconut source)
        thread = await Immortal.create(lambda _: keep_true(tvar))  #46 (line in Coconut source)
        await killThread(Immortal.threadId(thread))  #47 (line in Coconut source)

        @do  #49 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #50 (line in Coconut source)
        async def again() -> IO:  #50 (line in Coconut source)
            await atomically(writeTVar(tvar, False))  #51 (line in Coconut source)
            return becomes(tvar, True)  #52 (line in Coconut source)


        times = await replicateM(10, again())  #54 (line in Coconut source)
        await Immortal.stop(thread)  #55 (line in Coconut source)
        await Immortal.wait(thread)  #56 (line in Coconut source)
        await atomically(writeTVar(tvar, False))  #57 (line in Coconut source)
        await threadDelay(SOON)  #58 (line in Coconut source)
        at_last = await readTVarIO(tvar)  #59 (line in Coconut source)
        return pure((times, at_last))  #60 (line in Coconut source)


    assert unIO(program()) == ([Just(()),] * 10, False)  #62 (line in Coconut source)



def test_mortalize():  #65 (line in Coconut source)
    @do  #66 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #67 (line in Coconut source)
    async def program() -> IO:  #67 (line in Coconut source)
        tvar = await newTVarIO(True)  #68 (line in Coconut source)
        thread = await Immortal.createWithLabel("keeper", lambda _: keep_true(tvar))  #69 (line in Coconut source)
        await Immortal.mortalize(thread)  #70 (line in Coconut source)
        await Immortal.immortalize(thread)  #71 (line in Coconut source)
        await atomically(writeTVar(tvar, False))  #72 (line in Coconut source)
        first = await becomes(tvar, True)  #73 (line in Coconut source)
        await Immortal.mortalize(thread)  #74 (line in Coconut source)
        await atomically(writeTVar(tvar, False))  #75 (line in Coconut source)
        last = await becomes(tvar, True)  #76 (line in Coconut source)
        ended = await timeout(LONG, Immortal.wait(thread))  #77 (line in Coconut source)
        return pure((first, last, ended, Immortal.threadId(thread).thread.name))  #78 (line in Coconut source)


    assert unIO(program()) == (Just(()), Just(()), Just(()), "keeper")  #80 (line in Coconut source)



def test_stopping_itself():  #83 (line in Coconut source)
    @do  #84 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #85 (line in Coconut source)
    async def program() -> IO:  #85 (line in Coconut source)
        times = await newIORef(0)  #86 (line in Coconut source)

        @do  #88 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #89 (line in Coconut source)
        async def once(thread) -> IO:  #89 (line in Coconut source)
            await modifyIORef(times, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #90 (line in Coconut source)
            await Immortal.stop(thread)  #91 (line in Coconut source)
            return modifyIORef(times, (_coconut_complex_partial(_coconut.operator.add, {1: 100}, 2, ())))  #92 (line in Coconut source)


        thread = await Immortal.create(once)  #94 (line in Coconut source)
        ended = await timeout(LONG, Immortal.wait(thread))  #95 (line in Coconut source)
        count_ = await readIORef(times)  #96 (line in Coconut source)
        return pure((ended, count_))  #97 (line in Coconut source)


    assert unIO(program()) == (Just(()), 1)  #99 (line in Coconut source)



@_coconut_tco  #102 (line in Coconut source)
def finish(mortal, unexpected, action):  #102 (line in Coconut source)
    """What a callback gets when a thread's action ends for the first time, if it's called."""  #103 (line in Coconut source)

    @do  #105 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #106 (line in Coconut source)
    async def program() -> IO:  #106 (line in Coconut source)
        ended = await newTVarIO(nothing)  #107 (line in Coconut source)
        done = await newTVarIO(False)  #108 (line in Coconut source)

        @do  #110 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #111 (line in Coconut source)
        async def noted(result) -> IO:  #111 (line in Coconut source)
            return atomically(readTVar(ended).__bind__(  #112 (line in Coconut source)
                lambda old: writeTVar(  #113 (line in Coconut source)
                    ended, Just(result)  #114 (line in Coconut source)
                ) if old == nothing else STM.__pure__(())))  #115 (line in Coconut source)


        @do  #118 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #119 (line in Coconut source)
        async def work(thread) -> IO:  #119 (line in Coconut source)
            if mortal:  #120 (line in Coconut source)
                await Immortal.mortalize(thread)  #121 (line in Coconut source)
            await (  #122 (line in Coconut source)
                Immortal.onUnexpectedFinish(thread, noted, action) if unexpected  #123 (line in Coconut source)
                else Immortal.onFinish(noted, action))  #124 (line in Coconut source)
            await atomically(writeTVar(done, True))  #126 (line in Coconut source)
            return threadDelay(SOON)  #127 (line in Coconut source)


        thread = await Immortal.create(work)  #129 (line in Coconut source)
        await becomes(done, True)  #130 (line in Coconut source)
        await Immortal.stop(thread)  #131 (line in Coconut source)
        await Immortal.wait(thread)  #132 (line in Coconut source)
        return readTVarIO(ended)  #133 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(program())  #135 (line in Coconut source)



def test_callbacks():  #138 (line in Coconut source)
    done = threadDelay(10)  #139 (line in Coconut source)
    assert finish(False, False, done) == Just(Right(()))  #140 (line in Coconut source)
    assert finish(False, True, done) == Just(Right(()))  #141 (line in Coconut source)
    assert finish(True, True, done) == nothing  #142 (line in Coconut source)
    _coconut_case_match_to_0 = finish(False, False, throwIO(ErrorCall("bah!")))  #143 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_match_set_name_exc = _coconut_sentinel  #144 (line in Coconut source)
        exc = _coconut_sentinel  #144 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #144 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #144 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #144 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Left):  #144 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #144 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_2[0]  #144 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #144 (line in Coconut source)
    if _coconut_case_match_check_0:  #144 (line in Coconut source)
        exc = _coconut_match_set_name_exc  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
        assert (isinstance)(exc, ErrorCall) and str(exc) == "bah!"  #145 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
        assert False  #147 (line in Coconut source)



def test_other_monads():  #150 (line in Coconut source)
    @do  #151 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ReaderT": lambda: not TYPE_CHECKING and ReaderT})  #152 (line in Coconut source)
    async def work(_) -> ReaderT:  #152 (line in Coconut source)
        tvar = await ask  #153 (line in Coconut source)
        return liftIO(keep_true(tvar))  #154 (line in Coconut source)


    @do  #156 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #157 (line in Coconut source)
    async def program() -> IO:  #157 (line in Coconut source)
        tvar = await newTVarIO(False)  #158 (line in Coconut source)
        thread = await runReaderT(Immortal.create(work), tvar)  #159 (line in Coconut source)
        worked = await becomes(tvar, True)  #160 (line in Coconut source)
        await Immortal.stop(thread)  #161 (line in Coconut source)
        await Immortal.wait(thread)  #162 (line in Coconut source)
        return pure(worked)  #163 (line in Coconut source)


    assert unIO(program()) == Just(())  #165 (line in Coconut source)


# Delays:



def test_a_delay():  #171 (line in Coconut source)
    @do  #172 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #173 (line in Coconut source)
    async def program() -> IO:  #173 (line in Coconut source)
        delay = await newDelay(SOON)  #174 (line in Coconut source)
        before = await tryWaitDelayIO(delay)  #175 (line in Coconut source)
        rung = await timeout(LONG, atomically(waitDelay(delay)))  #176 (line in Coconut source)
        await updateDelay(delay, LONG)  # (too late)  #177 (line in Coconut source)
        await cancelDelay(delay)  #178 (line in Coconut source)
        after = await tryWaitDelayIO(delay)  #179 (line in Coconut source)
        return pure((before, rung, after))  #180 (line in Coconut source)


    assert unIO(program()) == (False, Just(()), True)  #182 (line in Coconut source)



def test_delays_of_nothing():  #185 (line in Coconut source)
    @do  #186 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #187 (line in Coconut source)
    async def program() -> IO:  #187 (line in Coconut source)
        delays = [await newDelay(0), await newDelay(-2**63)]  #188 (line in Coconut source)
        return pure([await tryWaitDelayIO(delay) for delay in delays])  #189 (line in Coconut source)


    assert unIO(program()) == [True, True]  #191 (line in Coconut source)



def test_updating_and_cancelling():  #194 (line in Coconut source)
    @do  #195 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #196 (line in Coconut source)
    async def program() -> IO:  #196 (line in Coconut source)
        sooner = await newDelay(2**31 - 1)  #197 (line in Coconut source)
        await updateDelay(sooner, SOON)  #198 (line in Coconut source)
        rung = await timeout(LONG, atomically(waitDelay(sooner)))  #199 (line in Coconut source)
        later = await newDelay(SOON)  #200 (line in Coconut source)
        await updateDelay(later, LONG)  #201 (line in Coconut source)
        cancelled = await newDelay(SOON)  #202 (line in Coconut source)
        await cancelDelay(cancelled)  #203 (line in Coconut source)
        await updateDelay(cancelled, 0)  #204 (line in Coconut source)
        await threadDelay(3 * SOON)  #205 (line in Coconut source)
        others = [await tryWaitDelayIO(later), await tryWaitDelayIO(cancelled)]  #206 (line in Coconut source)
        await cancelDelay(later)  #207 (line in Coconut source)
        return pure((rung, others, sooner == sooner, sooner == later))  #208 (line in Coconut source)


    assert unIO(program()) == (Just(()), [False, False], True, False)  #210 (line in Coconut source)



def test_waiting_for_one_of_two():  #213 (line in Coconut source)
    @do  #214 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #215 (line in Coconut source)
    async def program() -> IO:  #215 (line in Coconut source)
        first, second = [await newDelay(SOON), await newDelay(LONG)]  #216 (line in Coconut source)
        which = await atomically(  #217 (line in Coconut source)
            (orElse)(waitDelay(  #219 (line in Coconut source)
            second).__fmap__(const(2)),  #218 (line in Coconut source)
            waitDelay(first).__fmap__(const(1))))  #219 (line in Coconut source)
        await cancelDelay(second)  #221 (line in Coconut source)
        return pure(which)  #222 (line in Coconut source)


    assert unIO(program()) == 1  #224 (line in Coconut source)
