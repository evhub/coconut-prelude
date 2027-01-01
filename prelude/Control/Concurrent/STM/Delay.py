#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x42b9ec8b

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Control/Concurrent/STM/Delay.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM.Delay (the stm-delay package): a timer that a
transaction can wait for, and that can be put off, such as for a connection
that's to be closed once nothing has come from it for a while.

    @do
    async def serve(messages: TQueue[str]) -> IO[Unit]:
        idle = await newDelay(30_000_000)
        return _serving(messages, idle)

    @do
    async def _serving(messages, idle) -> IO[Unit]:
        next_ = await atomically(
            readTQueue(messages).__fmap__(Just) `orElse` waitDelay(idle).__fmap__(const(nothing))
        )
        match next_:
            case Just(message):
                await handle(message)
                await updateDelay(idle, 30_000_000)
                return _serving(messages, idle)
            case Nothing():
                return putStrLn("closing it")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

from prelude.base.classes import bind  #27 (line in Coconut source)
from prelude.base.classes import seqM  #27 (line in Coconut source)
from prelude.base.do_notation import do  #28 (line in Coconut source)
from prelude.base.io import IO  #29 (line in Coconut source)
from prelude.base.types import Just  #30 (line in Coconut source)
from prelude.base.types import Maybe  #30 (line in Coconut source)
from prelude.base.types import Nothing  #30 (line in Coconut source)
from prelude.base.types import Unit  #30 (line in Coconut source)
from prelude.base.types import nothing  #30 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #31 (line in Coconut source)
from prelude.Control.Concurrent import forkIOWithUnmask  #31 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #31 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #31 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryTakeMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import TVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVarIO  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import writeTVar  #38 (line in Coconut source)
from prelude.Control.Exception import mask_  #45 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #46 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #46 (line in Coconut source)
from prelude.Control.Monad.STM import check  #46 (line in Coconut source)


class _Timer(_coconut.NamedTuple("_Timer", [("thread", 'ThreadId'), ("right", 'MVar[Unit]')])):  #49 (line in Coconut source)
    """A thread that's waiting, and the right to end the wait, which either it takes, or whatever stops it."""  #50 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('thread', 'right')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        thread: ThreadId  #49 (line in Coconut source)
        right: MVar[Unit]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thread, right,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thread', 'right'))  #49 (line in Coconut source)

class Delay(_coconut.NamedTuple("Delay", [("delayVar", 'TVar[bool]'), ("delayTimer", 'MVar[Maybe[_Timer]]')])):  #53 (line in Coconut source)
    """
    data Delay
    -- a timer that goes off once, unless it's cancelled before that
    """  #57 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('delayVar', 'delayTimer')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        delayVar: TVar[bool]  #53 (line in Coconut source)
        delayTimer: MVar[Maybe[_Timer]]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delayVar, delayTimer,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #59 (line in Coconut source)
        return (_coconut.isinstance)(other, Delay) and self.delayVar == other.delayVar  #60 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #62 (line in Coconut source)
        return not self == other  #62 (line in Coconut source)


    def __hash__(self) -> int:  #64 (line in Coconut source)
        return hash(self.delayVar)  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delayVar', 'delayTimer'))  #64 (line in Coconut source)

@do  #67 (line in Coconut source)
@_coconut_lazy_annotated  #68 (line in Coconut source)
async def newDelay(microseconds: int) -> IO[Delay]:  #68 (line in Coconut source)
    """
    newDelay :: Int -> IO Delay
    -- goes off after some microseconds, or at once if there aren't any
    """  #72 (line in Coconut source)
    rung = await newTVarIO(microseconds <= 0)  #73 (line in Coconut source)
    timer = await mask_(_start(rung, microseconds) if microseconds > 0 else _NO_TIMER)  #74 (line in Coconut source)
    return newMVar(timer).__fmap__(_coconut_partial(Delay, rung))  #75 (line in Coconut source)



_NO_TIMER: IO[Maybe[_Timer]] = IO.__pure__(nothing)  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


@do  #81 (line in Coconut source)
@_coconut_lazy_annotated  #82 (line in Coconut source)
async def _start(rung: TVar[bool], microseconds: int) -> IO[Maybe[_Timer]]:  #82 (line in Coconut source)
    right = await newMVar(())  #83 (line in Coconut source)
    thread = await forkIOWithUnmask(lambda unmasked: unmasked(  #84 (line in Coconut source)
        (seqM)(threadDelay(max(microseconds, 0)), _ring(rung, right))))  #85 (line in Coconut source)
    return IO.__pure__(Just(_Timer(thread, right)))  #87 (line in Coconut source)



@do  #90 (line in Coconut source)
@_coconut_lazy_annotated  #91 (line in Coconut source)
async def _ring(rung: TVar[bool], right: MVar[Unit]) -> IO[Unit]:  #91 (line in Coconut source)
    mine = await tryTakeMVar(right)  #92 (line in Coconut source)
    return (  #93 (line in Coconut source)
        atomically(writeTVar(rung, True)) if (isinstance)(mine, Just) else IO.__pure__(()))  #94 (line in Coconut source)



@_coconut_tco  #98 (line in Coconut source)
def updateDelay(delay: Delay, microseconds: int) -> IO[Unit]:  #98 (line in Coconut source)
    """
    updateDelay :: Delay -> Int -> IO ()
    -- goes off some microseconds from now instead, unless it has already gone
    --  off or been cancelled
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(_replace_timer)(delay.delayTimer, _start(delay.delayVar, microseconds))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateDelay)  #98 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def cancelDelay(delay: Delay) -> IO[Unit]:  #107 (line in Coconut source)
    """
    cancelDelay :: Delay -> IO ()
    -- never goes off, unless it already has
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_replace_timer)(delay.delayTimer, _NO_TIMER)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelDelay)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _replace_timer(timer: MVar[Maybe[_Timer]], start: IO[Maybe[_Timer]]) -> IO[Unit]:  #115 (line in Coconut source)
    """Has another timer instead of one, if that's still waiting, and then ends its thread."""  #116 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mask_(takeMVar(timer).__bind__(lambda old: _instead(timer, start, old))),  #117 (line in Coconut source)
        (lambda stopped: stopped))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replace_timer)  #115 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def _instead(timer: MVar[Maybe[_Timer]], start: IO[Maybe[_Timer]], old: Maybe[_Timer]) -> IO[IO[Unit]]:  #122 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #122 (line in Coconut source)
            if _coconut.isinstance(old, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #122 (line in Coconut source)
                pass  #122 (line in Coconut source)
            elif _coconut.isinstance(old, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #122 (line in Coconut source)
                _coconut.match_unhandled(old)  #122 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(old))[0]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _Timer):  #122 (line in Coconut source)
                    pass  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #122 (line in Coconut source)
            else:  #122 (line in Coconut source)
                _coconut.match_must_be_total(old)  #122 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        if _coconut.isinstance(old, Just) and _coconut.bool():  #131 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(old))[0]  #131 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Timer)  #131 (line in Coconut source)
            thread = _coconut_case_item_0.thread  #131 (line in Coconut source)
            right = _coconut_case_item_0.right  #131 (line in Coconut source)
            return tryTakeMVar(right).__bind__(lambda mine: (  #132 (line in Coconut source)
                start.__bind__(_coconut_partial(putMVar, timer)).__fmap__(lambda _: killThread(thread))  #133 (line in Coconut source)
                if (isinstance)(mine, Just)  #134 (line in Coconut source)
                else putMVar(timer, nothing).__fmap__(IO.__pure__)))  #135 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
        if _coconut.is_instance(old, _coconut_case_instance_0):  #137 (line in Coconut source)
            return putMVar(timer, nothing).__fmap__(IO.__pure__)  #137 (line in Coconut source)


        raise _coconut.NotImplementedError  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('3 timer, start, old', {"timer": 'MVar[Maybe[_Timer]]', "start": 'IO[Maybe[_Timer]]', "old": 'Maybe[_Timer]', "return": 'IO[IO[Unit]]'})  #122 (line in Coconut source)
    def _instead(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("timer" not in _coconut_match_kwargs) and ("start" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                _coconut_match_set_name_timer = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[1]  #128 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #128 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #128 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #128 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Timer):  #128 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Timer and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, _Timer, '_Timer', 2)  #128 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #128 (line in Coconut source)
                                _coconut_match_set_name_thread = _coconut_match_temp_3[0]  #128 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_3[1]  #128 (line in Coconut source)
                                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                                    _coconut_match_check_0 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #128 (line in Coconut source)
                        _coconut_match_check_0 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                timer = _coconut_match_set_name_timer  #128 (line in Coconut source)
                start = _coconut_match_set_name_start  #128 (line in Coconut source)
                thread = _coconut_match_set_name_thread  #128 (line in Coconut source)
                right = _coconut_match_set_name_right  #128 (line in Coconut source)

                return _coconut_tail_call_of(tryTakeMVar(right).__bind__)(lambda mine: (  #132 (line in Coconut source)
                    start.__bind__(_coconut_partial(putMVar, timer)).__fmap__(lambda _: killThread(thread))  #133 (line in Coconut source)
                    if (isinstance)(mine, Just)  #134 (line in Coconut source)
                    else putMVar(timer, nothing).__fmap__(IO.__pure__)))  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("timer" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                _coconut_match_set_name_timer = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #137 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_0 = True  #137 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #137 (line in Coconut source)
                        _coconut_match_check_0 = None  #137 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                timer = _coconut_match_set_name_timer  #137 (line in Coconut source)

                return _coconut_tail_call_of(putMVar(timer, nothing).__fmap__)(IO.__pure__)  #137 (line in Coconut source)



        if not _coconut_match_check_0:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _instead', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #122 (line in Coconut source)




@_coconut_tco  #140 (line in Coconut source)
def waitDelay(delay: Delay) -> STM[Unit]:  #140 (line in Coconut source)
    """
    waitDelay :: Delay -> STM ()
    -- retries until it goes off
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(tryWaitDelay(delay).__bind__)(check)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitDelay)  #140 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def tryWaitDelay(delay: Delay) -> STM[bool]:  #148 (line in Coconut source)
    """
    tryWaitDelay :: Delay -> STM Bool
    -- whether it has gone off
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(readTVar)(delay.delayVar)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWaitDelay)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def tryWaitDelayIO(delay: Delay) -> IO[bool]:  #156 (line in Coconut source)
    """
    tryWaitDelayIO :: Delay -> IO Bool
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO)(delay.delayVar)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryWaitDelayIO)  #156 (line in Coconut source)


__all__ = [  #163 (line in Coconut source)
    "Delay",  #164 (line in Coconut source)
    "newDelay",  #165 (line in Coconut source)
    "updateDelay",  #166 (line in Coconut source)
    "cancelDelay",  #167 (line in Coconut source)
    "waitDelay",  #168 (line in Coconut source)
    "tryWaitDelay",  #169 (line in Coconut source)
    "tryWaitDelayIO"]  #170 (line in Coconut source)
