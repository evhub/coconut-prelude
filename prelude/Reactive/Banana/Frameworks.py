#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x66cb1876

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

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
from prelude.Control.Event.Handler import AddHandler  #22 (line in Coconut source)
from prelude.Control.Event.Handler import Handler  #22 (line in Coconut source)
from prelude.Control.Event.Handler import filterIO  #22 (line in Coconut source)
from prelude.Control.Event.Handler import mapIO  #22 (line in Coconut source)
from prelude.Control.Event.Handler import newAddHandler  #22 (line in Coconut source)
from prelude.Control.Event.Handler import register  #22 (line in Coconut source)
from prelude.Control.Monad.IO.Class import MonadIO  #25 (line in Coconut source)
from prelude.Data.IORef import newIORef  #26 (line in Coconut source)
from prelude.Data.IORef import readIORef  #26 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #26 (line in Coconut source)
from prelude.Reactive.Banana.Combinators import stepper  #27 (line in Coconut source)
from prelude.Reactive.Banana.Types import Behavior  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import Event  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import Future  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import Moment  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import MomentIO  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import Network  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import Step  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import always  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import asMoment  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import atStep  #28 (line in Coconut source)
from prelude.Reactive.Banana.Types import runMoment  #28 (line in Coconut source)


# Inputs:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #46 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def fromAddHandler(source: AddHandler[_coconut_typevar_A_0]) -> MomentIO[Event[_coconut_typevar_A_0]]:  #46 (line in Coconut source)
    """
    fromAddHandler :: AddHandler a -> MomentIO (Event a)
    -- an event for whenever the source's handlers are called
    """  #50 (line in Coconut source)

    @_coconut_tco  #52 (line in Coconut source)
    def listening(step: Step) -> Event[_coconut_typevar_A_0]:  #52 (line in Coconut source)
        network = step.network  #53 (line in Coconut source)
        key = object()  #54 (line in Coconut source)
        unIO(source.register(lambda x: IO(lambda: (network.fire(key, x), ())[1])))  #55 (line in Coconut source)
        return _coconut_tail_call_of(Event)(lambda now: Just(now.inputs[key]) if key in now.inputs else nothing)  #56 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(listening, None, lambda: {"Step": lambda: Step, "Event": lambda: Event, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #52 (line in Coconut source)


    return _coconut_tail_call_of(atStep)(listening)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAddHandler)  #46 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def fromChanges(initial: _coconut_typevar_A_1, source: AddHandler[_coconut_typevar_A_1]) -> MomentIO[Behavior[_coconut_typevar_A_1]]:  #61 (line in Coconut source)
    """
    fromChanges :: a -> AddHandler a -> MomentIO (Behavior a)
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of((bind))(fromAddHandler(source), _coconut_partial(stepper, initial))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromChanges)  #61 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def fromPoll(poll: IO[_coconut_typevar_A_2]) -> MomentIO[Behavior[_coconut_typevar_A_2]]:  #68 (line in Coconut source)
    """
    fromPoll :: IO a -> MomentIO (Behavior a)
    -- what an action gives, which is run at most once for each thing that happens
    """  #72 (line in Coconut source)
    key = object()  #73 (line in Coconut source)

    def polling(step: Step) -> _coconut_typevar_A_2:  #75 (line in Coconut source)
        if key not in step.polled:  #76 (line in Coconut source)
            step.polled[key] = unIO(poll)  # NOQA (a cache)  #77 (line in Coconut source)
        return step.polled[key]  #78 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(polling, None, lambda: {"Step": lambda: Step, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2})  #75 (line in Coconut source)


    return _coconut_tail_call_of(Moment.__pure__)(Behavior(polling, always))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPoll)  #68 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def newEvent() -> MomentIO[(_coconut.typing.Tuple[Event[T.Any], Handler[T.Any]])]:  #83 (line in Coconut source)
    """
    newEvent :: MomentIO (Event a, Handler a)
    -- an event, and the function that makes it occur
    """  #87 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #88 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_match_set_name_source = _coconut.unmatched  #88 (line in Coconut source)
            _coconut_match_set_name_fire = _coconut.unmatched  #88 (line in Coconut source)
            source = _coconut.unmatched  #88 (line in Coconut source)
            fire = _coconut.unmatched  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((source, fire))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #88 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((source, fire))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
        _coconut_match_set_name_source = _coconut_match_temp_0[0]  #88 (line in Coconut source)
        _coconut_match_set_name_fire = _coconut_match_temp_0[1]  #88 (line in Coconut source)
        if _coconut_match_kwargs:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((source, fire))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
        source = _coconut_match_set_name_source  #88 (line in Coconut source)
        fire = _coconut_match_set_name_fire  #88 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #88 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((source, fire))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda event: (event, fire), fromAddHandler(source))  #89 (line in Coconut source)

    return _coconut_tail_call_of((bind))(asMoment(liftIO(newAddHandler())), (_coconut_lambda_0))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newEvent)  #83 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def newBehavior(initial: _coconut_typevar_A_3) -> MomentIO[(_coconut.typing.Tuple[Behavior[_coconut_typevar_A_3], Handler[_coconut_typevar_A_3]])]:  #93 (line in Coconut source)
    """
    newBehavior :: a -> MomentIO (Behavior a, Handler a)
    -- a behavior, and the function that changes it
    """  #97 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #98 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_match_set_name_event = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_match_set_name_fire = _coconut.unmatched  #98 (line in Coconut source)
            event = _coconut.unmatched  #99 (line in Coconut source)
            fire = _coconut.unmatched  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((event, fire))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[0]  #98 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((event, fire))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
        _coconut_match_set_name_event = _coconut_match_temp_1[0]  #98 (line in Coconut source)
        _coconut_match_set_name_fire = _coconut_match_temp_1[1]  #98 (line in Coconut source)
        if _coconut_match_kwargs:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((event, fire))', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
        event = _coconut_match_set_name_event  #98 (line in Coconut source)
        fire = _coconut_match_set_name_fire  #98 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #98 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((event, fire))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #99 (line in Coconut source)
                lambda behavior: (behavior, fire),  #100 (line in Coconut source)
            stepper(initial, event))  #99 (line in Coconut source)

    return _coconut_tail_call_of((bind))(newEvent(), (_coconut_lambda_1))  #98 (line in Coconut source)


# Outputs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newBehavior)  #93 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def reactimate(event: Event[IO[T.Any]]) -> MomentIO[Unit]:  #108 (line in Coconut source)
    """
    reactimate :: Event (IO ()) -> MomentIO ()
    -- runs the event's actions when they occur
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(reactimate_)(event.__fmap__(Future.__pure__))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reactimate)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def reactimate_(event: Event[Future[IO[T.Any]]]) -> MomentIO[Unit]:  #116 (line in Coconut source)
    """
    reactimate' :: Event (Future (IO ())) -> MomentIO ()
    -- reactimate, for what's made from changes
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(lambda step: (step.network.outputs.append(event), ())[1])  # NOQA (a network is mutable)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reactimate_)  #116 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def changes(behavior: Behavior[_coconut_typevar_A_4]) -> MomentIO[Event[Future[_coconut_typevar_A_4]]]:  #124 (line in Coconut source)
    """
    changes :: Behavior a -> MomentIO (Event (Future a))
    -- when the behavior may have changed, and what to. It hasn't changed yet
    --  then, so its value is in the Future, which is for reactimate_
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(Moment.__pure__)(behavior.changed.__fmap__(lambda _: Future(behavior.at)))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changes)  #124 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def imposeChanges(behavior: Behavior[_coconut_typevar_A_5], event: Event[T.Any]) -> Behavior[_coconut_typevar_A_5]:  #133 (line in Coconut source)
    """
    imposeChanges :: Behavior a -> Event () -> Behavior a
    -- the same behavior, but its changes are when event occurs
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(Behavior)(behavior.at, event)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imposeChanges)  #133 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def execute(event: Event[MomentIO[_coconut_typevar_A_6]]) -> MomentIO[Event[_coconut_typevar_A_6]]:  #141 (line in Coconut source)
    """
    execute :: Event (MomentIO a) -> MomentIO (Event a)
    -- the results of doing the event's values when they occur, which can add to the network
    """  #145 (line in Coconut source)
    done: Event[_coconut_typevar_A_6] = Event(  #146 (line in Coconut source)
        lambda step: event.at(step).__fmap__(lambda m: unIO(runMoment(m, step))))  #147 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(lambda step: (step.network.effects.add(done), done)[1])  # NOQA (a network is mutable)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execute)  #141 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def liftIOLater(io: IO[T.Any]) -> MomentIO[Unit]:  #152 (line in Coconut source)
    """
    liftIOLater :: IO () -> MomentIO ()
    -- an action for when everything is there, at the end of compile or of the step
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(lambda step: (step.network.later.append(io), ())[1])  # NOQA (a network is mutable)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIOLater)  #152 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def mapEventIO(func: _coconut.typing.Callable[[_coconut_typevar_A_7], IO[_coconut_typevar_B_0]], event: Event[_coconut_typevar_A_7]) -> MomentIO[Event[_coconut_typevar_B_0]]:  #160 (line in Coconut source)
    """
    mapEventIO :: (a -> IO b) -> Event a -> MomentIO (Event b)
    -- an event of func's results, which occurs a little later
    """  #164 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #165 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        if TYPE_CHECKING:  #165 (line in Coconut source)
            _coconut_match_set_name_results = _coconut.unmatched  #165 (line in Coconut source)
            _coconut_match_set_name_fire = _coconut.unmatched  #165 (line in Coconut source)
            results = _coconut.unmatched  #165 (line in Coconut source)
            fire = _coconut.unmatched  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((results, fire))', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_args[0]  #165 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((results, fire))', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)
        _coconut_match_set_name_results = _coconut_match_temp_2[0]  #165 (line in Coconut source)
        _coconut_match_set_name_fire = _coconut_match_temp_2[1]  #165 (line in Coconut source)
        if _coconut_match_kwargs:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((results, fire))', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)
        results = _coconut_match_set_name_results  #165 (line in Coconut source)
        fire = _coconut_match_set_name_fire  #165 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #165 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((results, fire))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #165 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(  #167 (line in Coconut source)
            reactimate(event.__fmap__(lambda x: (bind)(func(x), fire))),  #166 (line in Coconut source)
            Moment.__pure__(results))  #167 (line in Coconut source)

    return _coconut_tail_call_of((bind))(newEvent(), (_coconut_lambda_2))  #165 (line in Coconut source)


# Networks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEventIO)  #160 (line in Coconut source)


class EventNetwork(_coconut.NamedTuple("EventNetwork", [("network", 'Network')])):  #174 (line in Coconut source)
    """
    data EventNetwork
    """  #177 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('network',)  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        network: Network  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (network,) = _coconut.data_field_getters(1)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)

    def __repr__(self) -> str:  #178 (line in Coconut source)
        return "<EventNetwork>"  #178 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('network',))  #178 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def compile(description: MomentIO[T.Any]) -> IO[EventNetwork]:  #181 (line in Coconut source)
    """
    compile :: MomentIO () -> IO EventNetwork
    -- a network from its description, which does nothing until it's actuated
    """  #185 (line in Coconut source)

    def compiling() -> EventNetwork:  #187 (line in Coconut source)
        network = Network()  #188 (line in Coconut source)
        _, actions = network.advance(  #189 (line in Coconut source)
            {}, lambda step: unIO(runMoment(asMoment(description), step)))  #190 (line in Coconut source)
        consume(map(unIO, actions))  #192 (line in Coconut source)
        return EventNetwork(network)  #193 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(compiling, None, lambda: {"EventNetwork": lambda: EventNetwork})  #187 (line in Coconut source)


    return _coconut_tail_call_of(IO)(compiling)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compile)  #181 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def _running(on: bool, network: EventNetwork) -> IO[Unit]:  #198 (line in Coconut source)
    def switching() -> Unit:  #199 (line in Coconut source)
        network.network.running = on  # NOQA (a network is mutable)  #200 (line in Coconut source)
        return ()  #201 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(switching, None, lambda: {"Unit": lambda: Unit})  #199 (line in Coconut source)


    return _coconut_tail_call_of(IO)(switching)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running)  #198 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def actuate(network: EventNetwork) -> IO[Unit]:  #206 (line in Coconut source)
    """
    actuate :: EventNetwork -> IO ()
    -- from now on, the network reacts to its inputs
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(_running)(True, network)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actuate)  #206 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def pause(network: EventNetwork) -> IO[Unit]:  #214 (line in Coconut source)
    """
    pause :: EventNetwork -> IO ()
    -- until it's actuated again, nothing that comes in changes anything
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_running)(False, network)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pause)  #214 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def getSize(network: EventNetwork) -> IO[int]:  #222 (line in Coconut source)
    """
    getSize :: EventNetwork -> IO Int
    -- how much the network remembers and does
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #227 (line in Coconut source)
        lambda: sum(  #228 (line in Coconut source)
            _coconut.map(  #229 (line in Coconut source)
                len, (  #230 (line in Coconut source)
                    network.network.latches,  #232 (line in Coconut source)
                    network.network.effects,  #233 (line in Coconut source)
                    network.network.outputs))))  #234 (line in Coconut source)


# Simple use:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSize)  #222 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #245 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #245 (line in Coconut source)

@do  #244 (line in Coconut source)
@_coconut_lazy_annotated  #245 (line in Coconut source)
async def interpretFrameworks(  #245 (line in Coconut source)
    func: _coconut.typing.Callable[[Event[_coconut_typevar_A_8]], MomentIO[Event[_coconut_typevar_B_1]]],  #246 (line in Coconut source)
    inputs: _coconut.typing.Sequence[Maybe[_coconut_typevar_A_8]]  #247 (line in Coconut source)
    ) -> IO[T.List[Maybe[_coconut_typevar_B_1]]]:  #248 (line in Coconut source)
    """
    interpretFrameworks :: (Event a -> MomentIO (Event b)) -> [Maybe a] -> IO [Maybe b]
    -- interpret, for what needs a MomentIO
    """  #252 (line in Coconut source)
    output = await newIORef(nothing)  #253 (line in Coconut source)
    source, fire = await newAddHandler()  #254 (line in Coconut source)

    @do  #256 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"MomentIO": lambda: not TYPE_CHECKING and MomentIO, "Unit": lambda: not TYPE_CHECKING and Unit})  #257 (line in Coconut source)
    async def describing() -> MomentIO[Unit]:  #257 (line in Coconut source)
        incoming = await fromAddHandler(source)  #258 (line in Coconut source)
        result = await func(incoming)  #259 (line in Coconut source)
        return reactimate(result.__fmap__(lambda x: writeIORef(output, Just(x))))  #260 (line in Coconut source)


    network = await compile(describing())  #262 (line in Coconut source)
    await actuate(network)  #263 (line in Coconut source)
    return IO(lambda: [unIO(_answer(output, fire, x)) for x in inputs])  #264 (line in Coconut source)



@do  #267 (line in Coconut source)
@_coconut_lazy_annotated  #268 (line in Coconut source)
async def _answer(  #268 (line in Coconut source)
    output: T.Any,  #269 (line in Coconut source)
    fire: Handler[T.Any],  #270 (line in Coconut source)
    x: Maybe[T.Any]  #271 (line in Coconut source)
    ) -> IO[Maybe[T.Any]]:  #272 (line in Coconut source)
    await writeIORef(output, nothing)  #273 (line in Coconut source)
    await (fire(x.x) if (isinstance)(x, Just) else IO.__pure__(()))  #274 (line in Coconut source)
    return readIORef(output)  #275 (line in Coconut source)



_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #278 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #285 (line in Coconut source)
def interpretAsHandler(  #278 (line in Coconut source)
    func: _coconut.typing.Callable[[Event[_coconut_typevar_A_9]], Moment[Event[_coconut_typevar_B_2]]],  #279 (line in Coconut source)
    source: AddHandler[_coconut_typevar_A_9]  #280 (line in Coconut source)
    ) -> AddHandler[_coconut_typevar_B_2]:  #281 (line in Coconut source)
    """
    interpretAsHandler :: (Event a -> Moment (Event b)) -> AddHandler a -> AddHandler b
    -- a source of what comes out of the event, from a source of what comes in
    """  #285 (line in Coconut source)

    @do  #287 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Handler": lambda: not TYPE_CHECKING and Handler, "_coconut_typevar_B_2": lambda: not TYPE_CHECKING and _coconut_typevar_B_2, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #288 (line in Coconut source)
    async def registering(handler: Handler[_coconut_typevar_B_2]) -> IO[IO[Unit]]:  #288 (line in Coconut source)
        describing = (  #289 (line in Coconut source)
            (bind)(  #292 (line in Coconut source)
            (bind)(  #291 (line in Coconut source)
            fromAddHandler(source),  #290 (line in Coconut source)
            func),  #291 (line in Coconut source)
            (lambda result: reactimate(result.__fmap__(handler)))))  #292 (line in Coconut source)
        network = await compile(describing)  #294 (line in Coconut source)
        await actuate(network)  #295 (line in Coconut source)
        return pure(pause(network))  #296 (line in Coconut source)


    return _coconut_tail_call_of(AddHandler)(registering)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretAsHandler)  #278 (line in Coconut source)


__all__ = [  #301 (line in Coconut source)
    "MomentIO",  #302 (line in Coconut source)
    "Future",  #303 (line in Coconut source)
    "AddHandler",  #304 (line in Coconut source)
    "Handler",  #305 (line in Coconut source)
    "register",  #306 (line in Coconut source)
    "mapIO",  #307 (line in Coconut source)
    "filterIO",  #308 (line in Coconut source)
    "newAddHandler",  #309 (line in Coconut source)
    "MonadIO",  #310 (line in Coconut source)
    "fromAddHandler",  #311 (line in Coconut source)
    "fromChanges",  #312 (line in Coconut source)
    "fromPoll",  #313 (line in Coconut source)
    "newEvent",  #314 (line in Coconut source)
    "newBehavior",  #315 (line in Coconut source)
    "reactimate",  #316 (line in Coconut source)
    "reactimate_",  #317 (line in Coconut source)
    "changes",  #318 (line in Coconut source)
    "imposeChanges",  #319 (line in Coconut source)
    "execute",  #320 (line in Coconut source)
    "liftIOLater",  #321 (line in Coconut source)
    "mapEventIO",  #322 (line in Coconut source)
    "EventNetwork",  #323 (line in Coconut source)
    "compile",  #324 (line in Coconut source)
    "actuate",  #325 (line in Coconut source)
    "pause",  #326 (line in Coconut source)
    "getSize",  #327 (line in Coconut source)
    "interpretFrameworks",  #328 (line in Coconut source)
    "interpretAsHandler"]  #329 (line in Coconut source)
