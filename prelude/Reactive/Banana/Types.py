#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1feccdbe

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/Reactive/Banana/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Reactive.Banana.Types: events, behaviors, and the networks that they're in.

A network goes on in steps, one for each value that comes in. An event is a
function that says whether it occurs in a step, and a behavior one that says
what its value is, and both are worked out when they're needed, at most once
in each step. What's remembered from one step to the next is in latches, which
all change together when everything else in the step has been worked out, so
that an event can depend on a behavior that depends on the event.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)
from weakref import WeakSet as _WeakSet  #13 (line in Coconut source)

from prelude.base.arithmetic import LiftedNum  #15 (line in Coconut source)
from prelude.base.classes import Monadic  #16 (line in Coconut source)
from prelude.base.classes import asActionOf  #16 (line in Coconut source)
from prelude.base.classes import lift  #16 (line in Coconut source)
from prelude.base.classes import liftA2  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import mempty  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.io import unIO  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #19 (line in Coconut source)
from prelude.Control.Monad.Fix import mfix  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #21 (line in Coconut source)
import prelude.base.num as _num  #22 (line in Coconut source)


# Steps:


class Step():  #28 (line in Coconut source)
    """A step of a network: what comes in, and what has been worked out already."""  #29 (line in Coconut source)

    def __init__(  #31 (line in Coconut source)
        self,  #32 (line in Coconut source)
        network: Network,  #33 (line in Coconut source)
        inputs: T.Any,  #34 (line in Coconut source)
        polled: _coconut.typing.Optional[T.Dict[T.Any, T.Any]]=None  #35 (line in Coconut source)
        ) -> None:  #36 (line in Coconut source)
        self.network = network  # NOQA (setting the fields of a new object)  #37 (line in Coconut source)
        self.inputs = inputs  # NOQA (setting the fields of a new object)  #38 (line in Coconut source)
        self.found: T.Dict[T.Any, T.Any] = {}  # NOQA (setting the fields of a new object)  #39 (line in Coconut source)
        self.polled: T.Dict[T.Any, T.Any] = {} if polled is None else polled  # NOQA (setting the fields of a new object)  #40 (line in Coconut source)


    def once(self, node: T.Any, find: _coconut.typing.Callable[[Step], T.Any]) -> T.Any:  #42 (line in Coconut source)
        """What find gives for the node, which is only called once in each step."""  #43 (line in Coconut source)
        if node not in self.found:  #44 (line in Coconut source)
            self.found[node] = _finding  # NOQA (a cache)  #45 (line in Coconut source)
            try:  #46 (line in Coconut source)
                self.found[node] = find(self)  # NOQA (a cache)  #47 (line in Coconut source)
            except BaseException:  #48 (line in Coconut source)
                del self.found[node]  # NOQA (a cache)  #49 (line in Coconut source)
                raise  #50 (line in Coconut source)
        found = self.found[node]  #51 (line in Coconut source)
        if found is _finding:  #52 (line in Coconut source)
            raise RecursionError(  #53 (line in Coconut source)
                "an event or behavior depends on itself, without a stepper or accumE in between")  #54 (line in Coconut source)
        return found  #56 (line in Coconut source)


    def after(self) -> Step:  #58 (line in Coconut source)
        """The moment just after this step, for what a behavior changes to."""  #59 (line in Coconut source)
        return Step(self.network, {}, self.polled)  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #60 (line in Coconut source)

_finding = object()  #63 (line in Coconut source)


# Events and behaviors:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #82 (line in Coconut source)
class Event(_coconut.typing.Generic[_coconut_typevar_A_0]):  #69 (line in Coconut source)
    """
    data Event a
    -- things that happen, each with a value: fmap changes the values, and
    --  mappend (<>) merges two events, putting together the values of what
    --  happens at the same time
    """  #75 (line in Coconut source)

    def __init__(self, occurrence: _coconut.typing.Callable[[Step], Maybe[_coconut_typevar_A_0]]) -> None:  #77 (line in Coconut source)
        self._occurrence = occurrence  # NOQA (setting the fields of a new object)  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def at(self, step: Step) -> Maybe[_coconut_typevar_A_0]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(step.once)(self, self._occurrence)  #80 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Event[_coconut_typevar_B_0]:  #82 (line in Coconut source)
        return Event(  #82 (line in Coconut source)
            lambda step: self.at(step).__fmap__(func))  #83 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __mappend__(self, other: Event[T.Any]) -> Event[T.Any]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(_merged)(  #86 (line in Coconut source)
            mappend, self, other)  #87 (line in Coconut source)


    @staticmethod  #90 (line in Coconut source)
    def __mempty__() -> Event[T.Any]:  #91 (line in Coconut source)
        return never  #91 (line in Coconut source)


    def __repr__(self) -> str:  #93 (line in Coconut source)
        return "<Event>"  #93 (line in Coconut source)


#: never :: Event a
#: -- an event that doesn't occur

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #93 (line in Coconut source)

never: Event[T.Any] = Event(const(nothing))  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


#: an event that occurs in every step
always: Event[Unit] = Event(const(Just(())))  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


def _merged(  #105 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #106 (line in Coconut source)
    one: Event[T.Any],  #107 (line in Coconut source)
    other: Event[T.Any]  #108 (line in Coconut source)
    ) -> Event[T.Any]:  #109 (line in Coconut source)
    return Event(lambda step: _both(func, one.at(step), other.at(step)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #105 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def _both(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: Maybe[T.Any], y: Maybe[T.Any]) -> Maybe[T.Any]:  #113 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_item_0 = x  #115 (line in Coconut source)
        _coconut_case_item_1 = y  #115 (line in Coconut source)
        if _coconut.bool():  #115 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #115 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #115 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Just)(_coconut_case_item_0)[0]  #115 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(Just)(_coconut_case_item_1)[0]  #115 (line in Coconut source)
            return Just(func(_coconut_case_x_0, _coconut_case_y_0))  #115 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #116 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(Just)(x)[0]  #116 (line in Coconut source)
            return Just(_coconut_case_x_1)  #116 (line in Coconut source)
        return y  #117 (line in Coconut source)


else:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    @_coconut_match_params('2 func, x, y', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'Maybe[T.Any]', "y": 'Maybe[T.Any]', "return": 'Maybe[T.Any]'})  #114 (line in Coconut source)
    def _both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #115 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2]  #115 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, Just)) and (_coconut.isinstance(_coconut_match_temp_1, Just)):  #115 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #115 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                func = _coconut_match_set_name_func  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)
                y = _coconut_match_set_name_y  #115 (line in Coconut source)

                return _coconut_tail_call_of(Just)(func(x, y))  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            if _coconut_match_args_len == 3:  #116 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just):  #116 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #117 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_6  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                y = _coconut_match_set_name_y  #117 (line in Coconut source)

                return y  #117 (line in Coconut source)



        if _coconut_match_check_0 is False:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _both:', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #138 (line in Coconut source)
class Behavior(LiftedNum, _num.FloatingNumber, _coconut.typing.Generic[_coconut_typevar_A_1]):  #120 (line in Coconut source)
    """
    data Behavior a
    -- a value that changes over time: an Applicative, whose arithmetic is
    --  that of the values
    """  #125 (line in Coconut source)

    def __init__(self, value: _coconut.typing.Callable[[Step], _coconut_typevar_A_1], changed: Event[T.Any]=never) -> None:  #127 (line in Coconut source)
        self._value = value  # NOQA (setting the fields of a new object)  #128 (line in Coconut source)
        self.changed = changed  # NOQA (setting the fields of a new object)  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def at(self, step: Step) -> _coconut_typevar_A_1:  #131 (line in Coconut source)
        return _coconut_tail_call_of(step.once)(self, self._value)  #131 (line in Coconut source)


    def __fmap__(  #133 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Behavior[_coconut_typevar_B_1]:  #134 (line in Coconut source)
        return Behavior(  #133 (line in Coconut source)
            lambda step: func(self.at(step)), self.changed)  #134 (line in Coconut source)


    @staticmethod  #137 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_2) -> Behavior[_coconut_typevar_B_2]:  #138 (line in Coconut source)
        return Behavior(const(x))  #138 (line in Coconut source)


    def __ap__(self, other: Behavior[T.Any]) -> Behavior[T.Any]:  #140 (line in Coconut source)
        return Behavior(  #140 (line in Coconut source)
            lambda step: T.cast(T.Any, self.at(step))(other.at(step)),  #141 (line in Coconut source)
            _merged(lambda x, _: x, self.changed, other.changed))  #142 (line in Coconut source)


    @_coconut_tco  #145 (line in Coconut source)
    def __mappend__(self, other: Behavior[T.Any]) -> Behavior[T.Any]:  #145 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #145 (line in Coconut source)
            mappend, self, other)  #146 (line in Coconut source)


    @staticmethod  #149 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def __mempty__() -> Behavior[T.Any]:  #150 (line in Coconut source)
        return _coconut_tail_call_of(Behavior.__pure__)(mempty)  #150 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def _over(self, func: T.Any) -> Behavior[T.Any]:  #152 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(func)  #152 (line in Coconut source)


    @_coconut_tco  #154 (line in Coconut source)
    def __signum__(self) -> Behavior[T.Any]:  #154 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.signum)  #154 (line in Coconut source)


    @_coconut_tco  #156 (line in Coconut source)
    def __exp__(self) -> Behavior[T.Any]:  #156 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.exp)  #156 (line in Coconut source)


    @_coconut_tco  #158 (line in Coconut source)
    def __expm1__(self) -> Behavior[T.Any]:  #158 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.expm1)  #158 (line in Coconut source)


    @_coconut_tco  #160 (line in Coconut source)
    def __log__(self) -> Behavior[T.Any]:  #160 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.log)  #160 (line in Coconut source)


    @_coconut_tco  #162 (line in Coconut source)
    def __log1p__(self) -> Behavior[T.Any]:  #162 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.log1p)  #162 (line in Coconut source)


    @_coconut_tco  #164 (line in Coconut source)
    def __sqrt__(self) -> Behavior[T.Any]:  #164 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.sqrt)  #164 (line in Coconut source)


    @_coconut_tco  #166 (line in Coconut source)
    def __sin__(self) -> Behavior[T.Any]:  #166 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.sin)  #166 (line in Coconut source)


    @_coconut_tco  #168 (line in Coconut source)
    def __cos__(self) -> Behavior[T.Any]:  #168 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.cos)  #168 (line in Coconut source)


    @_coconut_tco  #170 (line in Coconut source)
    def __tan__(self) -> Behavior[T.Any]:  #170 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.tan)  #170 (line in Coconut source)


    @_coconut_tco  #172 (line in Coconut source)
    def __asin__(self) -> Behavior[T.Any]:  #172 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.asin)  #172 (line in Coconut source)


    @_coconut_tco  #174 (line in Coconut source)
    def __acos__(self) -> Behavior[T.Any]:  #174 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.acos)  #174 (line in Coconut source)


    @_coconut_tco  #176 (line in Coconut source)
    def __atan__(self) -> Behavior[T.Any]:  #176 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.atan)  #176 (line in Coconut source)


    @_coconut_tco  #178 (line in Coconut source)
    def __sinh__(self) -> Behavior[T.Any]:  #178 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.sinh)  #178 (line in Coconut source)


    @_coconut_tco  #180 (line in Coconut source)
    def __cosh__(self) -> Behavior[T.Any]:  #180 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.cosh)  #180 (line in Coconut source)


    @_coconut_tco  #182 (line in Coconut source)
    def __tanh__(self) -> Behavior[T.Any]:  #182 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.tanh)  #182 (line in Coconut source)


    @_coconut_tco  #184 (line in Coconut source)
    def __asinh__(self) -> Behavior[T.Any]:  #184 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.asinh)  #184 (line in Coconut source)


    @_coconut_tco  #186 (line in Coconut source)
    def __acosh__(self) -> Behavior[T.Any]:  #186 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.acosh)  #186 (line in Coconut source)


    @_coconut_tco  #188 (line in Coconut source)
    def __atanh__(self) -> Behavior[T.Any]:  #188 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.atanh)  #188 (line in Coconut source)


    def __repr__(self) -> str:  #190 (line in Coconut source)
        return "<Behavior>"  #190 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #190 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #190 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #193 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #200 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #204 (line in Coconut source)
if TYPE_CHECKING:  #193 (line in Coconut source)
    class _coconut_data_fields_Future(_coconut.typing.Tuple['_coconut.typing.Callable[[Step], _coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #193 (line in Coconut source)
        __match_args__ = ('value',)  #193 (line in Coconut source)
        def __new__(cls, value: '_coconut.typing.Callable[[Step], _coconut_typevar_A_2]'):  #193 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #193 (line in Coconut source)
        @_coconut.property  #193 (line in Coconut source)
        def value(self) -> '_coconut.typing.Callable[[Step], _coconut_typevar_A_2]':  #193 (line in Coconut source)
            raise _coconut.NotImplementedError()  #193 (line in Coconut source)
else:  #193 (line in Coconut source)
    class _coconut_data_fields_Future(_coconut.typing.NamedTuple("Future", [("value", '_coconut.typing.Callable[[Step], _coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #193 (line in Coconut source)
        __slots__ = ()  #193 (line in Coconut source)
class Future(_coconut_data_fields_Future[_coconut_typevar_A_2], Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #193 (line in Coconut source)
    """
    newtype Future a
    -- a value that's only there once a step is over, from changes; it's for reactimate_
    """  #197 (line in Coconut source)

    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('value',)  #193 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        value: _coconut.typing.Callable[[Step], _coconut_typevar_A_2]  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)

    @staticmethod  #199 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_3) -> Future[_coconut_typevar_B_3]:  #200 (line in Coconut source)
        return Future(const(x))  #200 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_4]) -> Future[_coconut_typevar_B_4]:  #202 (line in Coconut source)
        return Future(_coconut_base_compose(self.value, (func, 0, False)))  #202 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], Future[_coconut_typevar_B_5]]) -> Future[_coconut_typevar_B_5]:  #204 (line in Coconut source)
        return Future(  #204 (line in Coconut source)
            lambda step: asActionOf(func(self.value(step)), _nullFuture).value(step))  #205 (line in Coconut source)


    def __repr__(self) -> str:  #208 (line in Coconut source)
        return "<Future>"  #208 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #208 (line in Coconut source)

_nullFuture: Future[T.Any] = Future(const(None))  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)


# Networks:


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #217 (line in Coconut source)
class Latch(_coconut.typing.Generic[_coconut_typevar_A_3]):  #217 (line in Coconut source)
    """What a network remembers, and how to find what it changes to in a step."""  #218 (line in Coconut source)

    def __init__(self, value: _coconut_typevar_A_3, change: _coconut.typing.Callable[[Step], Maybe[_coconut_typevar_A_3]]) -> None:  #220 (line in Coconut source)
        self.value = value  # NOQA (setting the fields of a new object)  #221 (line in Coconut source)
        self.change = change  # NOQA (setting the fields of a new object)  #222 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (setting the fields of a new object)  #222 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #239 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #264 (line in Coconut source)
class Network():  #225 (line in Coconut source)
    """
    A network's latches and events, of which it keeps only the ones that
    something else can still use, and its outputs.
    """  #229 (line in Coconut source)

    def __init__(self) -> None:  #231 (line in Coconut source)
        self.running = False  # NOQA (setting the fields of a new object)  #232 (line in Coconut source)
        self.lock: MVar[Unit] = unIO(newMVar(()))  # NOQA (setting the fields of a new object)  #233 (line in Coconut source)
        self.latches: _WeakSet[Latch[T.Any]] = _WeakSet()  # NOQA (setting the fields of a new object)  #234 (line in Coconut source)
        self.effects: _WeakSet[Event[T.Any]] = _WeakSet()  # NOQA (setting the fields of a new object)  #235 (line in Coconut source)
        self.outputs: T.List[Event[Future[IO[T.Any]]]] = []  # NOQA (setting the fields of a new object)  #236 (line in Coconut source)
        self.later: T.List[IO[T.Any]] = []  # NOQA (setting the fields of a new object)  #237 (line in Coconut source)


    @_coconut_tco  #239 (line in Coconut source)
    def advance(self, inputs: T.Any, starting: _coconut.typing.Callable[[Step], _coconut_typevar_A_4]) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, T.List[IO[T.Any]]]):  #239 (line in Coconut source)
        """Take a step: what starting gives, and the actions that have to be run now that it's over."""  #240 (line in Coconut source)

        def advancing() -> (_coconut.typing.Tuple[_coconut_typevar_A_4, T.List[IO[T.Any]]]):  #242 (line in Coconut source)
            step = Step(self, inputs)  #243 (line in Coconut source)
            started = starting(step)  #244 (line in Coconut source)
            consume((effect.at(step) for effect in list(self.effects)))  #245 (line in Coconut source)
            futures = [  #246 (line in Coconut source)
                action.x  #247 (line in Coconut source)
                for output in list(self.outputs)  #248 (line in Coconut source)
                for action in [output.at(step),] if  #249 (line in Coconut source)
                (isinstance)(action, Just)]  #250 (line in Coconut source)
            (  #252 (line in Coconut source)
                (consume)(  #255 (line in Coconut source)
                (starmap)(_coconut_complex_partial(setattr, {1: "value"}, 3, ()),  #254 (line in Coconut source)
                _changes(step, (), ()))))  #253 (line in Coconut source)
            after = step.after()  #257 (line in Coconut source)
            later = list(self.later)  #258 (line in Coconut source)
            self.later.clear()  # NOQA (this is what later is for)  #259 (line in Coconut source)
            return started, later + [future.value(after) for future in futures]  #260 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(advancing, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_A_4": lambda: _coconut_typevar_A_4, "T": lambda: T, "IO": lambda: IO})  #242 (line in Coconut source)


        return _coconut_tail_call_of(unIO)(withMVar(self.lock, lambda _: IO(advancing)))  #262 (line in Coconut source)


    def remember(self, latch: Latch[_coconut_typevar_A_5]) -> Latch[_coconut_typevar_A_5]:  #264 (line in Coconut source)
        """Change a latch in each step, for as long as something uses it."""  #265 (line in Coconut source)
        self.latches.add(latch)  # NOQA (a network is mutable)  #266 (line in Coconut source)
        return latch  #267 (line in Coconut source)


    def fire(self, source: T.Any, x: T.Any) -> None:  #269 (line in Coconut source)
        """A value comes in from a source."""  #270 (line in Coconut source)
        if self.running:  #271 (line in Coconut source)
            _, actions = self.advance({source: x}, const(None))  #272 (line in Coconut source)
            consume(map(unIO, actions))  #273 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #273 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def _changes(step: Step, seen: _coconut.typing.Sequence[Latch[T.Any]], changes: _coconut.typing.Sequence[(_coconut.typing.Tuple[Latch[T.Any], T.Any])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Latch[T.Any], T.Any])]:  #276 (line in Coconut source)
    """What each latch changes to, also those that are made while that's worked out."""  #277 (line in Coconut source)
    while True:  #276 (line in Coconut source)
        latches = [  #278 (line in Coconut source)
            latch  #279 (line in Coconut source)
            for latch in list(step.network.latches)  #280 (line in Coconut source)
            if all((latch is not known for known in seen))]  #281 (line in Coconut source)
        if not latches:  #283 (line in Coconut source)
            return changes  #284 (line in Coconut source)
        found = [  #285 (line in Coconut source)
            (latch, change.x)  #286 (line in Coconut source)
            for latch in latches  #287 (line in Coconut source)
            for change in [latch.change(step),] if  #288 (line in Coconut source)
            (isinstance)(change, Just)]  #289 (line in Coconut source)
        try:  #291 (line in Coconut source)
            _coconut_tre_check_0 = _changes is _coconut_recursive_func_0  #291 (line in Coconut source)
        except _coconut.NameError:  #291 (line in Coconut source)
            _coconut_tre_check_0 = False  #291 (line in Coconut source)
        if _coconut_tre_check_0:  #291 (line in Coconut source)
            (step, seen, changes,) = (step, (*seen, *latches), (*changes, *found),)  #291 (line in Coconut source)
            continue  #291 (line in Coconut source)
        else:  #291 (line in Coconut source)
            return _coconut_tail_call_of(_changes)(step, (*seen, *latches), (*changes, *found))  #291 (line in Coconut source)
        return None  #276 (line in Coconut source)





_coconut_recursive_func_0 = _changes  #276 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changes)  #276 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #306 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #308 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #312 (line in Coconut source)
if TYPE_CHECKING:  #297 (line in Coconut source)
    class _coconut_data_fields_Moment(_coconut.typing.Tuple['ReaderT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #297 (line in Coconut source)
        __match_args__ = ('unMoment',)  #297 (line in Coconut source)
        def __new__(cls, unMoment: 'ReaderT') -> 'Moment[_coconut.typing.Any]':  #297 (line in Coconut source)
            raise _coconut.NotImplementedError()  #297 (line in Coconut source)
        @_coconut.property  #297 (line in Coconut source)
        def unMoment(self) -> 'ReaderT':  #297 (line in Coconut source)
            raise _coconut.NotImplementedError()  #297 (line in Coconut source)
else:  #297 (line in Coconut source)
    class _coconut_data_fields_Moment(_coconut.typing.NamedTuple("Moment", [("unMoment", 'ReaderT')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #297 (line in Coconut source)
        __slots__ = ()  #297 (line in Coconut source)
class Moment(_coconut_data_fields_Moment[_coconut_typevar_A_6], Monadic[_coconut_typevar_A_6], _coconut.typing.Generic[_coconut_typevar_A_6]):  #297 (line in Coconut source)
    """
    newtype Moment a
    -- something to do at some moment, when behaviors have values, and events
    --  can be remembered from. Haskell has MomentIO too, for those with
    --  effects; here they're the same
    """  #303 (line in Coconut source)

    __slots__ = ()  #297 (line in Coconut source)
    _coconut_is_data = True  #297 (line in Coconut source)
    __match_args__ = ('unMoment',)  #297 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #297 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #297 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #297 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #297 (line in Coconut source)
    def __eq__(self, other):  #297 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #297 (line in Coconut source)
    def __hash__(self):  #297 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #297 (line in Coconut source)
    if not TYPE_CHECKING:  #297 (line in Coconut source)
        unMoment: ReaderT  #297 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #297 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #297 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #297 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #297 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unMoment,) = _coconut.data_field_getters(1)  #297 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #297 (line in Coconut source)

    @staticmethod  #305 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_6) -> Moment[_coconut_typevar_B_6]:  #306 (line in Coconut source)
        return Moment(ReaderT.__pure__(x))  #306 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_7]) -> Moment[_coconut_typevar_B_7]:  #308 (line in Coconut source)
        return Moment(  #308 (line in Coconut source)
            self.unMoment.__fmap__(func))  #309 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_6], Moment[_coconut_typevar_B_8]]) -> Moment[_coconut_typevar_B_8]:  #312 (line in Coconut source)
        return Moment(  #312 (line in Coconut source)
            self.unMoment.__bind__(lambda x: asMoment(func(x)).unMoment))  #313 (line in Coconut source)


    @staticmethod  #316 (line in Coconut source)
    @_coconut_tco  #317 (line in Coconut source)
    def __mfix__(func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> Moment[T.Any]:  #317 (line in Coconut source)
        return _coconut_tail_call_of(atStep)(  #317 (line in Coconut source)
            lambda step: unIO(mfix(lambda again: runMoment(asMoment(func(again)), step))))  #318 (line in Coconut source)


    @staticmethod  #321 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Moment[T.Any]:  #322 (line in Coconut source)
        return Moment(ReaderT.__liftIO__(io))  #322 (line in Coconut source)


    @staticmethod  #324 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    def __mempty__() -> Moment[T.Any]:  #325 (line in Coconut source)
        return _coconut_tail_call_of(Moment.__pure__)(mempty)  #325 (line in Coconut source)


    @_coconut_tco  #327 (line in Coconut source)
    def __mappend__(self, other: Moment[T.Any]) -> Moment[T.Any]:  #327 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #327 (line in Coconut source)
            mappend, self, other)  #328 (line in Coconut source)


    def __repr__(self) -> str:  #331 (line in Coconut source)
        return "<Moment>"  #331 (line in Coconut source)


#: newtype MomentIO a -- a Moment, which can have effects here too

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unMoment',))  #331 (line in Coconut source)

MomentIO = Moment  #335 (line in Coconut source)


_nullMoment: Moment[T.Any] = Moment.__pure__(None)  #338 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #338 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def asMoment(m: T.Any) -> Moment[T.Any]:  #341 (line in Coconut source)
    """Resolves placeholders like pure(x) and liftIO(io) to Moment."""  #342 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullMoment)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asMoment)  #341 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #346 (line in Coconut source)

def atStep(func: _coconut.typing.Callable[[Step], _coconut_typevar_A_7]) -> Moment[_coconut_typevar_A_7]:  #346 (line in Coconut source)
    """A Moment from what it does with the step that it's in."""  #347 (line in Coconut source)
    return Moment(ReaderT(lambda step: IO(lambda: func(step))))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atStep)  #346 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def runMoment(m: Moment[_coconut_typevar_A_8], step: Step) -> IO[_coconut_typevar_A_8]:  #351 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(  #351 (line in Coconut source)
        asMoment(m).unMoment, step)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMoment)  #351 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #356 (line in Coconut source)

@_coconut_tco  #356 (line in Coconut source)
def newLatch(value: _coconut_typevar_A_9, change: _coconut.typing.Callable[[Step], Maybe[_coconut_typevar_A_9]]) -> Moment[Latch[_coconut_typevar_A_9]]:  #356 (line in Coconut source)
    """Something for the network to remember, from its value and how it changes."""  #357 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(lambda step: step.network.remember(Latch(value, change)))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newLatch)  #356 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def liftMoment(m: Moment[_coconut_typevar_A_10]) -> T.Any:  #361 (line in Coconut source)
    """
    liftMoment :: MonadMoment m => Moment a -> m a
    -- what's made from moments (stepper, accumE, ...) is a Moment here, so
    --  this is for monad transformers over it
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(lift)(m)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftMoment)  #361 (line in Coconut source)


__all__ = [  #370 (line in Coconut source)
    "Event",  #371 (line in Coconut source)
    "Behavior",  #372 (line in Coconut source)
    "Moment",  #373 (line in Coconut source)
    "MomentIO",  #374 (line in Coconut source)
    "Future",  #375 (line in Coconut source)
    "liftMoment"]  #376 (line in Coconut source)
