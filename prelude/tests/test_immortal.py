#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6cbe987d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_immortal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Control.Immortal and Control.Concurrent.STM.Delay, mostly those of their packages."""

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
#: long enough for something else to be done first, even on a busy computer
A_WHILE = 1000000  #24 (line in Coconut source)
#: long enough for anything to have happened, if nothing goes wrong
LONG = 20000000  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def becomes(tvar, value):  #29 (line in Coconut source)
    """Waits until a TVar has some value, for as long as it takes, up to a limit."""  #30 (line in Coconut source)
    return _coconut_tail_call_of(timeout)(LONG, atomically(readTVar(tvar).__bind__(lambda x: check(x == value))))  #31 (line in Coconut source)



@do  #34 (line in Coconut source)
@_coconut_lazy_annotated  #35 (line in Coconut source)
async def _kept_true(tvar) -> STM[Unit]:  #35 (line in Coconut source)
    value = await readTVar(tvar)  #36 (line in Coconut source)
    await check(not value)  #37 (line in Coconut source)
    return writeTVar(tvar, True)  #38 (line in Coconut source)



@_coconut_tco  #41 (line in Coconut source)
def keep_true(tvar):  #41 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_kept_true(tvar))  #41 (line in Coconut source)



def test_it_goes_on():  #44 (line in Coconut source)
    @do  #45 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #46 (line in Coconut source)
    async def program() -> IO:  #46 (line in Coconut source)
        tvar = await newTVarIO(False)  #47 (line in Coconut source)
        thread = await Immortal.create(lambda _: keep_true(tvar))  #48 (line in Coconut source)
        await killThread(Immortal.threadId(thread))  #49 (line in Coconut source)

        @do  #51 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #52 (line in Coconut source)
        async def again() -> IO:  #52 (line in Coconut source)
            await atomically(writeTVar(tvar, False))  #53 (line in Coconut source)
            return becomes(tvar, True)  #54 (line in Coconut source)


        times = await replicateM(10, again())  #56 (line in Coconut source)
        await Immortal.stop(thread)  #57 (line in Coconut source)
        await Immortal.wait(thread)  #58 (line in Coconut source)
        await atomically(writeTVar(tvar, False))  #59 (line in Coconut source)
        await threadDelay(SOON)  #60 (line in Coconut source)
        at_last = await readTVarIO(tvar)  #61 (line in Coconut source)
        return pure((times, at_last))  #62 (line in Coconut source)


    assert unIO(program()) == ([Just(()),] * 10, False)  #64 (line in Coconut source)



def test_mortalize():  #67 (line in Coconut source)
    @do  #68 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #69 (line in Coconut source)
    async def program() -> IO:  #69 (line in Coconut source)
        tvar = await newTVarIO(True)  #70 (line in Coconut source)
        thread = await Immortal.createWithLabel("keeper", lambda _: keep_true(tvar))  #71 (line in Coconut source)
        await Immortal.mortalize(thread)  #72 (line in Coconut source)
        await Immortal.immortalize(thread)  #73 (line in Coconut source)
        await atomically(writeTVar(tvar, False))  #74 (line in Coconut source)
        first = await becomes(tvar, True)  #75 (line in Coconut source)
        await Immortal.mortalize(thread)  #76 (line in Coconut source)
        await atomically(writeTVar(tvar, False))  #77 (line in Coconut source)
        last = await becomes(tvar, True)  #78 (line in Coconut source)
        ended = await timeout(LONG, Immortal.wait(thread))  #79 (line in Coconut source)
        return pure((first, last, ended, Immortal.threadId(thread).thread.name))  #80 (line in Coconut source)


    assert unIO(program()) == (Just(()), Just(()), Just(()), "keeper")  #82 (line in Coconut source)



def test_stopping_itself():  #85 (line in Coconut source)
    @do  #86 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #87 (line in Coconut source)
    async def program() -> IO:  #87 (line in Coconut source)
        times = await newIORef(0)  #88 (line in Coconut source)

        @do  #90 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #91 (line in Coconut source)
        async def once(thread) -> IO:  #91 (line in Coconut source)
            await modifyIORef(times, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #92 (line in Coconut source)
            await Immortal.stop(thread)  #93 (line in Coconut source)
            return modifyIORef(times, (_coconut_complex_partial(_coconut.operator.add, {1: 100}, 2, ())))  #94 (line in Coconut source)


        thread = await Immortal.create(once)  #96 (line in Coconut source)
        ended = await timeout(LONG, Immortal.wait(thread))  #97 (line in Coconut source)
        count_ = await readIORef(times)  #98 (line in Coconut source)
        return pure((ended, count_))  #99 (line in Coconut source)


    assert unIO(program()) == (Just(()), 1)  #101 (line in Coconut source)



@_coconut_tco  #104 (line in Coconut source)
def finish(mortal, unexpected, action):  #104 (line in Coconut source)
    """What a callback gets when a thread's action ends for the first time, if it's called."""  #105 (line in Coconut source)

    @do  #107 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #108 (line in Coconut source)
    async def program() -> IO:  #108 (line in Coconut source)
        ended = await newTVarIO(nothing)  #109 (line in Coconut source)
        done = await newTVarIO(False)  #110 (line in Coconut source)

        @do  #112 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #113 (line in Coconut source)
        async def noted(result) -> IO:  #113 (line in Coconut source)
            return atomically(readTVar(ended).__bind__(  #114 (line in Coconut source)
                lambda old: writeTVar(  #115 (line in Coconut source)
                    ended, Just(result)  #116 (line in Coconut source)
                ) if old == nothing else STM.__pure__(())))  #117 (line in Coconut source)


        @do  #120 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #121 (line in Coconut source)
        async def work(thread) -> IO:  #121 (line in Coconut source)
            if mortal:  #122 (line in Coconut source)
                await Immortal.mortalize(thread)  #123 (line in Coconut source)
            await (  #124 (line in Coconut source)
                Immortal.onUnexpectedFinish(thread, noted, action) if unexpected  #125 (line in Coconut source)
                else Immortal.onFinish(noted, action))  #126 (line in Coconut source)
            await atomically(writeTVar(done, True))  #128 (line in Coconut source)
            return threadDelay(SOON)  #129 (line in Coconut source)


        thread = await Immortal.create(work)  #131 (line in Coconut source)
        await becomes(done, True)  #132 (line in Coconut source)
        await Immortal.stop(thread)  #133 (line in Coconut source)
        await Immortal.wait(thread)  #134 (line in Coconut source)
        return readTVarIO(ended)  #135 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(program())  #137 (line in Coconut source)



def test_callbacks():  #140 (line in Coconut source)
    done = threadDelay(10)  #141 (line in Coconut source)
    assert finish(False, False, done) == Just(Right(()))  #142 (line in Coconut source)
    assert finish(False, True, done) == Just(Right(()))  #143 (line in Coconut source)
    assert finish(True, True, done) == nothing  #144 (line in Coconut source)
    _coconut_case_match_to_0 = finish(False, False, throwIO(ErrorCall("bah!")))  #145 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #146 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_match_set_name_exc = _coconut.unmatched  #146 (line in Coconut source)
        exc = _coconut.unmatched  #146 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #146 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #146 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #146 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #146 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #146 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_2[0]  #146 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #146 (line in Coconut source)
    if _coconut_case_match_check_0:  #146 (line in Coconut source)
        exc = _coconut_match_set_name_exc  #146 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
        assert (isinstance)(exc, ErrorCall) and str(exc) == "bah!"  #147 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
        assert False  #149 (line in Coconut source)



def test_other_monads():  #152 (line in Coconut source)
    @do  #153 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ReaderT": lambda: not TYPE_CHECKING and ReaderT})  #154 (line in Coconut source)
    async def work(_) -> ReaderT:  #154 (line in Coconut source)
        tvar = await ask  #155 (line in Coconut source)
        return liftIO(keep_true(tvar))  #156 (line in Coconut source)


    @do  #158 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #159 (line in Coconut source)
    async def program() -> IO:  #159 (line in Coconut source)
        tvar = await newTVarIO(False)  #160 (line in Coconut source)
        thread = await runReaderT(Immortal.create(work), tvar)  #161 (line in Coconut source)
        worked = await becomes(tvar, True)  #162 (line in Coconut source)
        await Immortal.stop(thread)  #163 (line in Coconut source)
        await Immortal.wait(thread)  #164 (line in Coconut source)
        return pure(worked)  #165 (line in Coconut source)


    assert unIO(program()) == Just(())  #167 (line in Coconut source)


# Delays:



def test_a_delay():  #173 (line in Coconut source)
    @do  #174 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #175 (line in Coconut source)
    async def program() -> IO:  #175 (line in Coconut source)
        delay = await newDelay(A_WHILE)  #176 (line in Coconut source)
        before = await tryWaitDelayIO(delay)  #177 (line in Coconut source)
        rung = await timeout(LONG, atomically(waitDelay(delay)))  #178 (line in Coconut source)
        await updateDelay(delay, LONG)  # (too late)  #179 (line in Coconut source)
        await cancelDelay(delay)  #180 (line in Coconut source)
        after = await tryWaitDelayIO(delay)  #181 (line in Coconut source)
        return pure((before, rung, after))  #182 (line in Coconut source)


    assert unIO(program()) == (False, Just(()), True)  #184 (line in Coconut source)



def test_delays_of_nothing():  #187 (line in Coconut source)
    @do  #188 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #189 (line in Coconut source)
    async def program() -> IO:  #189 (line in Coconut source)
        delays = [await newDelay(0), await newDelay(-2**63)]  #190 (line in Coconut source)
        return pure([await tryWaitDelayIO(delay) for delay in delays])  #191 (line in Coconut source)


    assert unIO(program()) == [True, True]  #193 (line in Coconut source)



def test_updating_and_cancelling():  #196 (line in Coconut source)
    @do  #197 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #198 (line in Coconut source)
    async def program() -> IO:  #198 (line in Coconut source)
        sooner = await newDelay(2**31 - 1)  #199 (line in Coconut source)
        await updateDelay(sooner, SOON)  #200 (line in Coconut source)
        rung = await timeout(LONG, atomically(waitDelay(sooner)))  #201 (line in Coconut source)
        later = await newDelay(A_WHILE)  #202 (line in Coconut source)
        await updateDelay(later, LONG)  #203 (line in Coconut source)
        cancelled = await newDelay(A_WHILE)  #204 (line in Coconut source)
        await cancelDelay(cancelled)  #205 (line in Coconut source)
        await updateDelay(cancelled, 0)  #206 (line in Coconut source)
        await threadDelay(A_WHILE + SOON)  #207 (line in Coconut source)
        others = [await tryWaitDelayIO(later), await tryWaitDelayIO(cancelled)]  #208 (line in Coconut source)
        await cancelDelay(later)  #209 (line in Coconut source)
        return pure((rung, others, sooner == sooner, sooner == later))  #210 (line in Coconut source)


    assert unIO(program()) == (Just(()), [False, False], True, False)  #212 (line in Coconut source)



def test_waiting_for_one_of_two():  #215 (line in Coconut source)
    @do  #216 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO})  #217 (line in Coconut source)
    async def program() -> IO:  #217 (line in Coconut source)
        first, second = [await newDelay(SOON), await newDelay(LONG)]  #218 (line in Coconut source)
        which = await atomically(  #219 (line in Coconut source)
            (orElse)(waitDelay(  #221 (line in Coconut source)
            second).__fmap__(const(2)),  #220 (line in Coconut source)
            waitDelay(first).__fmap__(const(1))))  #221 (line in Coconut source)
        await cancelDelay(second)  #223 (line in Coconut source)
        return pure(which)  #224 (line in Coconut source)


    assert unIO(program()) == 1  #226 (line in Coconut source)
