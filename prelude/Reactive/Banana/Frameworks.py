#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcb3313dc

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../prelude-source/Reactive/Banana/Frameworks.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Reactive.Banana.Frameworks: networks of events that come from somewhere, and
do something.

    @do
    async def network(clicks: AddHandler[Unit]) -> MomentIO[Unit]:
        eClick = await fromAddHandler(clicks)
        bCount = await accumB(0, fmap(const((.+1)), eClick))
        eCount = await changes(bCount)
        return reactimate_(fmap(fmap$(print), eCount))

    running = await compile(network(clicks))
    await actuate(running)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.classes import bind  #18 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import liftIO  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.classes import seqM  #18 (line in Coconut source)
from prelude.base.do_notation import do  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.io import unIO  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Control.Event.Handler import AddHandler  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Control.Event.Handler import Handler  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Control.Event.Handler import filterIO  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Control.Event.Handler import mapIO  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Control.Event.Handler import newAddHandler  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Control.Event.Handler import register  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Control.Monad.IO.Class import MonadIO  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.IORef import newIORef  #26 (line in Coconut source)
from prelude.Data.IORef import readIORef  #26 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #26 (line in Coconut source)
from prelude.Reactive.Banana.Combinators import stepper  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Behavior  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import Event  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import Future  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import Moment  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import MomentIO  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import Network  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import Step  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import always  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import asMoment  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import atStep  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import runMoment  # NOQA (re-exported)  #28 (line in Coconut source)


# Inputs:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def fromAddHandler(source: AddHandler[_coconut_typevar_A_0]) -> MomentIO[Event[_coconut_typevar_A_0]]:  #36 (line in Coconut source)
    """
    fromAddHandler :: AddHandler a -> MomentIO (Event a)
    -- an event for whenever the source's handlers are called
    """  #40 (line in Coconut source)

    @_coconut_tco  #42 (line in Coconut source)
    def listening(step: Step) -> Event[_coconut_typevar_A_0]:  #42 (line in Coconut source)
        network = step.network  #43 (line in Coconut source)
        key = object()  #44 (line in Coconut source)
        unIO(source.register(lambda x: IO(lambda: (network.fire(key, x), ())[1])))  #45 (line in Coconut source)
        return _coconut_tail_call_of(Event)(lambda now: Just(now.inputs[key]) if key in now.inputs else nothing)  #46 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(listening, None, lambda: {"Step": lambda: Step, "Event": lambda: Event, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #42 (line in Coconut source)


    return _coconut_tail_call_of(atStep)(listening)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAddHandler)  #36 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def fromChanges(initial: _coconut_typevar_A_1, source: AddHandler[_coconut_typevar_A_1]) -> MomentIO[Behavior[_coconut_typevar_A_1]]:  #51 (line in Coconut source)
    """
    fromChanges :: a -> AddHandler a -> MomentIO (Behavior a)
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of((bind))(fromAddHandler(source), _coconut_partial(stepper, initial))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromChanges)  #51 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def fromPoll(poll: IO[_coconut_typevar_A_2]) -> MomentIO[Behavior[_coconut_typevar_A_2]]:  #58 (line in Coconut source)
    """
    fromPoll :: IO a -> MomentIO (Behavior a)
    -- what an action gives, which is run at most once for each thing that happens
    """  #62 (line in Coconut source)
    key = object()  #63 (line in Coconut source)

    def polling(step: Step) -> _coconut_typevar_A_2:  #65 (line in Coconut source)
        if key not in step.polled:  #66 (line in Coconut source)
            step.polled[key] = unIO(poll)  # NOQA (a cache)  #67 (line in Coconut source)
        return step.polled[key]  #68 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(polling, None, lambda: {"Step": lambda: Step, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2})  #65 (line in Coconut source)


    return _coconut_tail_call_of(Moment.__pure__)(Behavior(polling, always))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPoll)  #58 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def newEvent() -> MomentIO[(_coconut.typing.Tuple[Event[T.Any], Handler[T.Any]])]:  #73 (line in Coconut source)
    """
    newEvent :: MomentIO (Event a, Handler a)
    -- an event, and the function that makes it occur
    """  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #78 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        _coconut_match_check_0 = False  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_match_set_name_source = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_match_set_name_fire = _coconut_sentinel  #78 (line in Coconut source)
            source = _coconut_sentinel  #78 (line in Coconut source)
            fire = _coconut_sentinel  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if _coconut_match_args_len == 1:  #78 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #78 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #78 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_0[0]  #78 (line in Coconut source)
                _coconut_match_set_name_fire = _coconut_match_temp_0[1]  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
        if _coconut_match_check_0:  #78 (line in Coconut source)
            source = _coconut_match_set_name_source  #78 (line in Coconut source)
            fire = _coconut_match_set_name_fire  #78 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #78 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'asMoment(liftIO(newAddHandler())) `bind` (def ((source, fire)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
        if _coconut_match_check_0 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('asMoment(liftIO(newAddHandler())) `bind` (def ((source, fire)) => (', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda event: (event, fire), fromAddHandler(source))  #79 (line in Coconut source)

    return _coconut_tail_call_of((bind))(asMoment(liftIO(newAddHandler())), (_coconut_lambda_0))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newEvent)  #73 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def newBehavior(initial: _coconut_typevar_A_3) -> MomentIO[(_coconut.typing.Tuple[Behavior[_coconut_typevar_A_3], Handler[_coconut_typevar_A_3]])]:  #83 (line in Coconut source)
    """
    newBehavior :: a -> MomentIO (Behavior a, Handler a)
    -- a behavior, and the function that changes it
    """  #87 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #88 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        _coconut_match_check_1 = False  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_sentinel  #88 (line in Coconut source)
            _coconut_match_set_name_fire = _coconut_sentinel  #88 (line in Coconut source)
            event = _coconut_sentinel  #88 (line in Coconut source)
            fire = _coconut_sentinel  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        if _coconut_match_args_len == 1:  #88 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #88 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #88 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_1[0]  #88 (line in Coconut source)
                _coconut_match_set_name_fire = _coconut_match_temp_1[1]  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_1 = True  #88 (line in Coconut source)
        if _coconut_match_check_1:  #88 (line in Coconut source)
            event = _coconut_match_set_name_event  #88 (line in Coconut source)
            fire = _coconut_match_set_name_fire  #88 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #88 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'newEvent() `bind` (def ((event, fire)) => stepper(initial, event) |> \\fmap$(behavior => (behavior, fire)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
        if _coconut_match_check_1 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('newEvent() `bind` (def ((event, fire)) => stepper(initial, event) |> \\fmap$(behavior => (behavior, fire)))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda behavior: (behavior, fire), stepper(initial, event))  #88 (line in Coconut source)

    return _coconut_tail_call_of((bind))(newEvent(), (_coconut_lambda_1))  #88 (line in Coconut source)


# Outputs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newBehavior)  #83 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def reactimate(event: Event[IO[T.Any]]) -> MomentIO[Unit]:  #94 (line in Coconut source)
    """
    reactimate :: Event (IO ()) -> MomentIO ()
    -- runs the event's actions when they occur
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(reactimate_)(event.__fmap__(Future.__pure__))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reactimate)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def reactimate_(event: Event[Future[IO[T.Any]]]) -> MomentIO[Unit]:  #102 (line in Coconut source)
    """
    reactimate' :: Event (Future (IO ())) -> MomentIO ()
    -- reactimate, for what's made from changes
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(lambda step: (step.network.outputs.append(event), ())[1])  # NOQA (a network is mutable)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reactimate_)  #102 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def changes(behavior: Behavior[_coconut_typevar_A_4]) -> MomentIO[Event[Future[_coconut_typevar_A_4]]]:  #110 (line in Coconut source)
    """
    changes :: Behavior a -> MomentIO (Event (Future a))
    -- when the behavior may have changed, and what to. It hasn't changed yet
    --  then, so its value is in the Future, which is for reactimate_
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(Moment.__pure__)(behavior.changed.__fmap__(lambda _: Future(behavior.at)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changes)  #110 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def imposeChanges(behavior: Behavior[_coconut_typevar_A_5], event: Event[T.Any]) -> Behavior[_coconut_typevar_A_5]:  #119 (line in Coconut source)
    """
    imposeChanges :: Behavior a -> Event () -> Behavior a
    -- the same behavior, but its changes are when event occurs
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(Behavior)(behavior.at, event)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imposeChanges)  #119 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def execute(event: Event[MomentIO[_coconut_typevar_A_6]]) -> MomentIO[Event[_coconut_typevar_A_6]]:  #127 (line in Coconut source)
    """
    execute :: Event (MomentIO a) -> MomentIO (Event a)
    -- the results of doing the event's values when they occur, which can add to the network
    """  #131 (line in Coconut source)
    done: Event[_coconut_typevar_A_6] = Event(  #132 (line in Coconut source)
        lambda step: event.at(step).__fmap__(lambda m: unIO(runMoment(m, step))))  #133 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(lambda step: (step.network.effects.add(done), done)[1])  # NOQA (a network is mutable)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execute)  #127 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def liftIOLater(io: IO[T.Any]) -> MomentIO[Unit]:  #138 (line in Coconut source)
    """
    liftIOLater :: IO () -> MomentIO ()
    -- an action for when everything is there, at the end of compile or of the step
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(lambda step: (step.network.later.append(io), ())[1])  # NOQA (a network is mutable)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIOLater)  #138 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def mapEventIO(func: _coconut.typing.Callable[[_coconut_typevar_A_7], IO[_coconut_typevar_B_0]], event: Event[_coconut_typevar_A_7]) -> MomentIO[Event[_coconut_typevar_B_0]]:  #146 (line in Coconut source)
    """
    mapEventIO :: (a -> IO b) -> Event a -> MomentIO (Event b)
    -- an event of func's results, which occurs a little later
    """  #150 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #151 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        _coconut_match_check_2 = False  #151 (line in Coconut source)
        if TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_match_set_name_results = _coconut_sentinel  #151 (line in Coconut source)
            _coconut_match_set_name_fire = _coconut_sentinel  #151 (line in Coconut source)
            results = _coconut_sentinel  #151 (line in Coconut source)
            fire = _coconut_sentinel  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        if _coconut_match_args_len == 1:  #151 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #151 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #151 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_2[0]  #151 (line in Coconut source)
                _coconut_match_set_name_fire = _coconut_match_temp_2[1]  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_2 = True  #151 (line in Coconut source)
        if _coconut_match_check_2:  #151 (line in Coconut source)
            results = _coconut_match_set_name_results  #151 (line in Coconut source)
            fire = _coconut_match_set_name_fire  #151 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #151 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'newEvent() `bind` (def ((results, fire)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)
        if _coconut_match_check_2 is False:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('newEvent() `bind` (def ((results, fire)) => (', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(reactimate(event.__fmap__(lambda x: (bind)(func(x), fire))), Moment.__pure__(results))  #152 (line in Coconut source)

    return _coconut_tail_call_of((bind))(newEvent(), (_coconut_lambda_2))  #151 (line in Coconut source)


# Networks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEventIO)  #146 (line in Coconut source)


class EventNetwork(_coconut.typing.NamedTuple("EventNetwork", [("network", 'Network')])):  #159 (line in Coconut source)
    """
    data EventNetwork
    """  #162 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('network',)  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        network: Network  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (network,) = _coconut.data_field_getters(1)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)

    def __repr__(self) -> str:  #163 (line in Coconut source)
        return "<EventNetwork>"  #163 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('network',))  #163 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def compile(description: MomentIO[T.Any]) -> IO[EventNetwork]:  #166 (line in Coconut source)
    """
    compile :: MomentIO () -> IO EventNetwork
    -- a network from its description, which does nothing until it's actuated
    """  #170 (line in Coconut source)

    def compiling() -> EventNetwork:  #172 (line in Coconut source)
        network = Network()  #173 (line in Coconut source)
        _, actions = network.advance(  #174 (line in Coconut source)
            {}, lambda step: unIO(runMoment(asMoment(description), step)))  #175 (line in Coconut source)
        consume(map(unIO, actions))  #177 (line in Coconut source)
        return EventNetwork(network)  #178 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(compiling, None, lambda: {"EventNetwork": lambda: EventNetwork})  #172 (line in Coconut source)


    return _coconut_tail_call_of(IO)(compiling)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compile)  #166 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _running(on: bool, network: EventNetwork) -> IO[Unit]:  #183 (line in Coconut source)
    def switching() -> Unit:  #184 (line in Coconut source)
        network.network.running = on  # NOQA (a network is mutable)  #185 (line in Coconut source)
        return ()  #186 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(switching, None, lambda: {"Unit": lambda: Unit})  #184 (line in Coconut source)


    return _coconut_tail_call_of(IO)(switching)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running)  #183 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def actuate(network: EventNetwork) -> IO[Unit]:  #191 (line in Coconut source)
    """
    actuate :: EventNetwork -> IO ()
    -- from now on, the network reacts to its inputs
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(_running)(True, network)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actuate)  #191 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def pause(network: EventNetwork) -> IO[Unit]:  #199 (line in Coconut source)
    """
    pause :: EventNetwork -> IO ()
    -- until it's actuated again, nothing that comes in changes anything
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_running)(False, network)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pause)  #199 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def getSize(network: EventNetwork) -> IO[int]:  #207 (line in Coconut source)
    """
    getSize :: EventNetwork -> IO Int
    -- how much the network remembers and does
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #212 (line in Coconut source)
        lambda: sum(  #213 (line in Coconut source)
            map(  #214 (line in Coconut source)
                len, (  #215 (line in Coconut source)
                    network.network.latches,  #217 (line in Coconut source)
                    network.network.effects,  #218 (line in Coconut source)
                    network.network.outputs))))  #219 (line in Coconut source)


# Simple use:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSize)  #207 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #229 (line in Coconut source)

@do  #229 (line in Coconut source)
async def interpretFrameworks(  #230 (line in Coconut source)
    func: _coconut.typing.Callable[[Event[_coconut_typevar_A_8]], MomentIO[Event[_coconut_typevar_B_1]]],  #231 (line in Coconut source)
    inputs: _coconut.typing.Sequence[Maybe[_coconut_typevar_A_8]]  #232 (line in Coconut source)
    ) -> IO[T.List[Maybe[_coconut_typevar_B_1]]]:  #233 (line in Coconut source)
    """
    interpretFrameworks :: (Event a -> MomentIO (Event b)) -> [Maybe a] -> IO [Maybe b]
    -- interpret, for what needs a MomentIO
    """  #237 (line in Coconut source)
    output = await newIORef(nothing)  #238 (line in Coconut source)
    source, fire = await newAddHandler()  #239 (line in Coconut source)

    @do  #241 (line in Coconut source)
    async def describing() -> MomentIO[Unit]:  #242 (line in Coconut source)
        incoming = await fromAddHandler(source)  #243 (line in Coconut source)
        result = await func(incoming)  #244 (line in Coconut source)
        return reactimate(result.__fmap__(lambda x: writeIORef(output, Just(x))))  #245 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(describing, None, lambda: {"MomentIO": lambda: MomentIO, "Unit": lambda: Unit})  #241 (line in Coconut source)


    network = await compile(describing())  #247 (line in Coconut source)
    await actuate(network)  #248 (line in Coconut source)
    return IO(lambda: [unIO(_answer(output, fire, x)) for x in inputs])  #249 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretFrameworks)  #229 (line in Coconut source)


@do  #252 (line in Coconut source)
async def _answer(  #253 (line in Coconut source)
    output: T.Any,  #254 (line in Coconut source)
    fire: Handler[T.Any],  #255 (line in Coconut source)
    x: Maybe[T.Any]  #256 (line in Coconut source)
    ) -> IO[Maybe[T.Any]]:  #257 (line in Coconut source)
    await writeIORef(output, nothing)  #258 (line in Coconut source)
    await (fire(x.x) if (isinstance)(x, Just) else IO.__pure__(()))  #259 (line in Coconut source)
    return readIORef(output)  #260 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #252 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #263 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #263 (line in Coconut source)
def interpretAsHandler(  #263 (line in Coconut source)
    func: _coconut.typing.Callable[[Event[_coconut_typevar_A_9]], Moment[Event[_coconut_typevar_B_2]]],  #264 (line in Coconut source)
    source: AddHandler[_coconut_typevar_A_9]  #265 (line in Coconut source)
    ) -> AddHandler[_coconut_typevar_B_2]:  #266 (line in Coconut source)
    """
    interpretAsHandler :: (Event a -> Moment (Event b)) -> AddHandler a -> AddHandler b
    -- a source of what comes out of the event, from a source of what comes in
    """  #270 (line in Coconut source)

    @do  #272 (line in Coconut source)
    async def registering(handler: Handler[_coconut_typevar_B_2]) -> IO[IO[Unit]]:  #273 (line in Coconut source)
        describing = (  #274 (line in Coconut source)
            (bind)(  #277 (line in Coconut source)
            (bind)(  #276 (line in Coconut source)
            fromAddHandler(source),  #275 (line in Coconut source)
            func),  #276 (line in Coconut source)
            (lambda result: reactimate(result.__fmap__(handler)))))  #277 (line in Coconut source)
        network = await compile(describing)  #279 (line in Coconut source)
        await actuate(network)  #280 (line in Coconut source)
        return pure(pause(network))  #281 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(registering, None, lambda: {"Handler": lambda: Handler, "_coconut_typevar_B_2": lambda: _coconut_typevar_B_2, "IO": lambda: IO, "Unit": lambda: Unit})  #272 (line in Coconut source)


    return _coconut_tail_call_of(AddHandler)(registering)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretAsHandler)  #263 (line in Coconut source)


__all__ = [  #286 (line in Coconut source)
    "MomentIO",  #287 (line in Coconut source)
    "Future",  #288 (line in Coconut source)
    "AddHandler",  #289 (line in Coconut source)
    "Handler",  #290 (line in Coconut source)
    "register",  #291 (line in Coconut source)
    "mapIO",  #292 (line in Coconut source)
    "filterIO",  #293 (line in Coconut source)
    "newAddHandler",  #294 (line in Coconut source)
    "MonadIO",  #295 (line in Coconut source)
    "fromAddHandler",  #296 (line in Coconut source)
    "fromChanges",  #297 (line in Coconut source)
    "fromPoll",  #298 (line in Coconut source)
    "newEvent",  #299 (line in Coconut source)
    "newBehavior",  #300 (line in Coconut source)
    "reactimate",  #301 (line in Coconut source)
    "reactimate_",  #302 (line in Coconut source)
    "changes",  #303 (line in Coconut source)
    "imposeChanges",  #304 (line in Coconut source)
    "execute",  #305 (line in Coconut source)
    "liftIOLater",  #306 (line in Coconut source)
    "mapEventIO",  #307 (line in Coconut source)
    "EventNetwork",  #308 (line in Coconut source)
    "compile",  #309 (line in Coconut source)
    "actuate",  #310 (line in Coconut source)
    "pause",  #311 (line in Coconut source)
    "getSize",  #312 (line in Coconut source)
    "interpretFrameworks",  #313 (line in Coconut source)
    "interpretAsHandler"]  #314 (line in Coconut source)
