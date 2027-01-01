#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb6fb5980

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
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
from prelude.Control.Monad.Newtype import MonadNewtype  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #22 (line in Coconut source)
import prelude.base.num as _num  #23 (line in Coconut source)


# Steps:


class Step():  #29 (line in Coconut source)
    """A step of a network: what comes in, and what has been worked out already."""  #30 (line in Coconut source)

    def __init__(  #32 (line in Coconut source)
        self,  #33 (line in Coconut source)
        network: Network,  #34 (line in Coconut source)
        inputs: T.Any,  #35 (line in Coconut source)
        polled: _coconut.typing.Optional[T.Dict[T.Any, T.Any]]=None  #36 (line in Coconut source)
        ) -> None:  #37 (line in Coconut source)
        self.network = network  # NOQA (setting the fields of a new object)  #38 (line in Coconut source)
        self.inputs = inputs  # NOQA (setting the fields of a new object)  #39 (line in Coconut source)
        self.found: T.Dict[T.Any, T.Any] = {}  # NOQA (setting the fields of a new object)  #40 (line in Coconut source)
        self.polled: T.Dict[T.Any, T.Any] = {} if polled is None else polled  # NOQA (setting the fields of a new object)  #41 (line in Coconut source)


    def once(self, node: T.Any, find: _coconut.typing.Callable[[Step], T.Any]) -> T.Any:  #43 (line in Coconut source)
        """What find gives for the node, which is only called once in each step."""  #44 (line in Coconut source)
        if node not in self.found:  #45 (line in Coconut source)
            self.found[node] = _finding  # NOQA (a cache)  #46 (line in Coconut source)
            try:  #47 (line in Coconut source)
                self.found[node] = find(self)  # NOQA (a cache)  #48 (line in Coconut source)
            except BaseException:  #49 (line in Coconut source)
                del self.found[node]  # NOQA (a cache)  #50 (line in Coconut source)
                raise  #51 (line in Coconut source)
        found = self.found[node]  #52 (line in Coconut source)
        if found is _finding:  #53 (line in Coconut source)
            raise RecursionError(  #54 (line in Coconut source)
                "an event or behavior depends on itself, without a stepper or accumE in between")  #55 (line in Coconut source)
        return found  #57 (line in Coconut source)


    def after(self) -> Step:  #59 (line in Coconut source)
        """The moment just after this step, for what a behavior changes to."""  #60 (line in Coconut source)
        return Step(self.network, {}, self.polled)  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #61 (line in Coconut source)

_finding = object()  #64 (line in Coconut source)


# Events and behaviors:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #83 (line in Coconut source)
class Event(_coconut.typing.Generic[_coconut_typevar_A_0]):  #70 (line in Coconut source)
    """
    data Event a
    -- things that happen, each with a value: fmap changes the values, and
    --  mappend (<>) merges two events, putting together the values of what
    --  happens at the same time
    """  #76 (line in Coconut source)

    def __init__(self, occurrence: _coconut.typing.Callable[[Step], Maybe[_coconut_typevar_A_0]]) -> None:  #78 (line in Coconut source)
        self._occurrence = occurrence  # NOQA (setting the fields of a new object)  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def at(self, step: Step) -> Maybe[_coconut_typevar_A_0]:  #81 (line in Coconut source)
        return _coconut_tail_call_of(step.once)(self, self._occurrence)  #81 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Event[_coconut_typevar_B_0]:  #83 (line in Coconut source)
        return Event(  #83 (line in Coconut source)
            lambda step: self.at(step).__fmap__(func))  #84 (line in Coconut source)


    @_coconut_tco  #87 (line in Coconut source)
    def __mappend__(self, other: Event[T.Any]) -> Event[T.Any]:  #87 (line in Coconut source)
        return _coconut_tail_call_of(_merged)(  #87 (line in Coconut source)
            mappend, self, other)  #88 (line in Coconut source)


    @staticmethod  #91 (line in Coconut source)
    def __mempty__() -> Event[T.Any]:  #92 (line in Coconut source)
        return never  #92 (line in Coconut source)


    def __repr__(self) -> str:  #94 (line in Coconut source)
        return "<Event>"  #94 (line in Coconut source)


    #: never :: Event a
    #: -- an event that doesn't occur

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

never: Event[T.Any] = Event(const(nothing))  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


#: an event that occurs in every step
always: Event[Unit] = Event(const(Just(())))  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


def _merged(  #106 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #107 (line in Coconut source)
    one: Event[T.Any],  #108 (line in Coconut source)
    other: Event[T.Any]  #109 (line in Coconut source)
    ) -> Event[T.Any]:  #110 (line in Coconut source)
    return Event(lambda step: _both(func, one.at(step), other.at(step)))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #106 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def _both(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: Maybe[T.Any], y: Maybe[T.Any]) -> Maybe[T.Any]:  #114 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        _coconut_case_item_0 = x  #116 (line in Coconut source)
        _coconut_case_item_1 = y  #116 (line in Coconut source)
        if _coconut.bool():  #116 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #116 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #116 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #116 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #116 (line in Coconut source)
            return Just(func(_coconut_case_x_0, _coconut_case_y_0))  #116 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #117 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #117 (line in Coconut source)
            return Just(_coconut_case_x_1)  #117 (line in Coconut source)
        return y  #118 (line in Coconut source)


else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('2 func, x, y', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'Maybe[T.Any]', "y": 'Maybe[T.Any]', "return": 'Maybe[T.Any]'})  #114 (line in Coconut source)
    def _both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        if not TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #114 (line in Coconut source)
        if not _coconut_match_check_0:  #116 (line in Coconut source)
            if not TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 3 else False  #116 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #116 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #116 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #116 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #116 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #116 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_3 is not None):  #116 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #116 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_3[0]  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_0 = True  #116 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #116 (line in Coconut source)
                            _coconut_match_check_0 = None  #116 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Just, 'Just', 1, ())  #116 (line in Coconut source)
                if _coconut_match_check_0:  #116 (line in Coconut source)
                    func = _coconut_match_set_name_func  #116 (line in Coconut source)
                    x = _coconut_match_set_name_x  #116 (line in Coconut source)
                    y = _coconut_match_set_name_y  #116 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(func(x, y))  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #117 (line in Coconut source)
                if _coconut_match_args_len == 3:  #117 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #117 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #117 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #117 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                _coconut_match_check_0 = True  #117 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #117 (line in Coconut source)
                            _coconut_match_check_0 = None  #117 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #117 (line in Coconut source)
                if _coconut_match_check_0:  #117 (line in Coconut source)
                    x = _coconut_match_set_name_x  #117 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #118 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_6  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                y = _coconut_match_set_name_y  #118 (line in Coconut source)

                return y  #118 (line in Coconut source)



        if not _coconut_match_check_0:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _both', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #114 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #121 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #139 (line in Coconut source)
class Behavior(LiftedNum, _num.FloatingNumber, _coconut.typing.Generic[_coconut_typevar_A_1]):  #121 (line in Coconut source)
    """
    data Behavior a
    -- a value that changes over time: an Applicative, whose arithmetic is
    --  that of the values
    """  #126 (line in Coconut source)

    def __init__(self, value: _coconut.typing.Callable[[Step], _coconut_typevar_A_1], changed: Event[T.Any]=never) -> None:  #128 (line in Coconut source)
        self._value = value  # NOQA (setting the fields of a new object)  #129 (line in Coconut source)
        self.changed = changed  # NOQA (setting the fields of a new object)  #130 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def at(self, step: Step) -> _coconut_typevar_A_1:  #132 (line in Coconut source)
        return _coconut_tail_call_of(step.once)(self, self._value)  #132 (line in Coconut source)


    def __fmap__(  #134 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Behavior[_coconut_typevar_B_1]:  #135 (line in Coconut source)
        return Behavior(  #134 (line in Coconut source)
            lambda step: func(self.at(step)), self.changed)  #135 (line in Coconut source)


    @staticmethod  #138 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_2) -> Behavior[_coconut_typevar_B_2]:  #139 (line in Coconut source)
        return Behavior(const(x))  #139 (line in Coconut source)


    def __ap__(self, other: Behavior[T.Any]) -> Behavior[T.Any]:  #141 (line in Coconut source)
        return Behavior(  #141 (line in Coconut source)
            lambda step: T.cast(T.Any, self.at(step))(other.at(step)),  #142 (line in Coconut source)
            _merged(lambda x, _: x, self.changed, other.changed))  #143 (line in Coconut source)


    @_coconut_tco  #146 (line in Coconut source)
    def __mappend__(self, other: Behavior[T.Any]) -> Behavior[T.Any]:  #146 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #146 (line in Coconut source)
            mappend, self, other)  #147 (line in Coconut source)


    @staticmethod  #150 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def __mempty__() -> Behavior[T.Any]:  #151 (line in Coconut source)
        return _coconut_tail_call_of(Behavior.__pure__)(mempty)  #151 (line in Coconut source)


    @_coconut_tco  #153 (line in Coconut source)
    def _over(self, func: T.Any) -> Behavior[T.Any]:  #153 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(func)  #153 (line in Coconut source)


    @_coconut_tco  #155 (line in Coconut source)
    def __signum__(self) -> Behavior[T.Any]:  #155 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.signum)  #155 (line in Coconut source)


    @_coconut_tco  #157 (line in Coconut source)
    def __exp__(self) -> Behavior[T.Any]:  #157 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.exp)  #157 (line in Coconut source)


    @_coconut_tco  #159 (line in Coconut source)
    def __expm1__(self) -> Behavior[T.Any]:  #159 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.expm1)  #159 (line in Coconut source)


    @_coconut_tco  #161 (line in Coconut source)
    def __log__(self) -> Behavior[T.Any]:  #161 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.log)  #161 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __log1p__(self) -> Behavior[T.Any]:  #163 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.log1p)  #163 (line in Coconut source)


    @_coconut_tco  #165 (line in Coconut source)
    def __sqrt__(self) -> Behavior[T.Any]:  #165 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.sqrt)  #165 (line in Coconut source)


    @_coconut_tco  #167 (line in Coconut source)
    def __sin__(self) -> Behavior[T.Any]:  #167 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.sin)  #167 (line in Coconut source)


    @_coconut_tco  #169 (line in Coconut source)
    def __cos__(self) -> Behavior[T.Any]:  #169 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.cos)  #169 (line in Coconut source)


    @_coconut_tco  #171 (line in Coconut source)
    def __tan__(self) -> Behavior[T.Any]:  #171 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.tan)  #171 (line in Coconut source)


    @_coconut_tco  #173 (line in Coconut source)
    def __asin__(self) -> Behavior[T.Any]:  #173 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.asin)  #173 (line in Coconut source)


    @_coconut_tco  #175 (line in Coconut source)
    def __acos__(self) -> Behavior[T.Any]:  #175 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.acos)  #175 (line in Coconut source)


    @_coconut_tco  #177 (line in Coconut source)
    def __atan__(self) -> Behavior[T.Any]:  #177 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.atan)  #177 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def __sinh__(self) -> Behavior[T.Any]:  #179 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.sinh)  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def __cosh__(self) -> Behavior[T.Any]:  #181 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.cosh)  #181 (line in Coconut source)


    @_coconut_tco  #183 (line in Coconut source)
    def __tanh__(self) -> Behavior[T.Any]:  #183 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.tanh)  #183 (line in Coconut source)


    @_coconut_tco  #185 (line in Coconut source)
    def __asinh__(self) -> Behavior[T.Any]:  #185 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.asinh)  #185 (line in Coconut source)


    @_coconut_tco  #187 (line in Coconut source)
    def __acosh__(self) -> Behavior[T.Any]:  #187 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.acosh)  #187 (line in Coconut source)


    @_coconut_tco  #189 (line in Coconut source)
    def __atanh__(self) -> Behavior[T.Any]:  #189 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_num.atanh)  #189 (line in Coconut source)


    def __repr__(self) -> str:  #191 (line in Coconut source)
        return "<Behavior>"  #191 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #191 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #191 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #205 (line in Coconut source)
if TYPE_CHECKING:  #194 (line in Coconut source)
    class _coconut_data_fields_Future(_coconut.typing.Tuple['_coconut.typing.Callable[[Step], _coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #194 (line in Coconut source)
        __match_args__ = ('value',)  #194 (line in Coconut source)
        def __new__(cls, value: '_coconut.typing.Callable[[Step], _coconut_typevar_A_2]'):  #194 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #194 (line in Coconut source)
        @_coconut.property  #194 (line in Coconut source)
        def value(self) -> '_coconut.typing.Callable[[Step], _coconut_typevar_A_2]':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    class _coconut_data_fields_Future(_coconut.NamedTuple("Future", [("value", '_coconut.typing.Callable[[Step], _coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #194 (line in Coconut source)
        __slots__ = ()  #194 (line in Coconut source)
class Future(_coconut_data_fields_Future[_coconut_typevar_A_2], Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #194 (line in Coconut source)
    """
    newtype Future a
    -- a value that's only there once a step is over, from changes; it's for reactimate_
    """  #198 (line in Coconut source)

    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ('value',)  #194 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        value: _coconut.typing.Callable[[Step], _coconut_typevar_A_2]  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #194 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #194 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #194 (line in Coconut source)
        __iter_getitem__ = None  #194 (line in Coconut source)

    @staticmethod  #200 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_3) -> Future[_coconut_typevar_B_3]:  #201 (line in Coconut source)
        return Future(const(x))  #201 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_4]) -> Future[_coconut_typevar_B_4]:  #203 (line in Coconut source)
        return Future(_coconut_base_compose(self.value, (func, 0, False)))  #203 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], Future[_coconut_typevar_B_5]]) -> Future[_coconut_typevar_B_5]:  #205 (line in Coconut source)
        return Future(  #205 (line in Coconut source)
            lambda step: asActionOf(func(self.value(step)), _nullFuture).value(step))  #206 (line in Coconut source)


    def __repr__(self) -> str:  #209 (line in Coconut source)
        return "<Future>"  #209 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #209 (line in Coconut source)

_nullFuture: Future[T.Any] = Future(const(None))  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)


# Networks:


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #218 (line in Coconut source)
class Latch(_coconut.typing.Generic[_coconut_typevar_A_3]):  #218 (line in Coconut source)
    """What a network remembers, and how to find what it changes to in a step."""  #219 (line in Coconut source)

    def __init__(self, value: _coconut_typevar_A_3, change: _coconut.typing.Callable[[Step], Maybe[_coconut_typevar_A_3]]) -> None:  #221 (line in Coconut source)
        self.value = value  # NOQA (setting the fields of a new object)  #222 (line in Coconut source)
        self.change = change  # NOQA (setting the fields of a new object)  #223 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (setting the fields of a new object)  #223 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #240 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #265 (line in Coconut source)
class Network():  #226 (line in Coconut source)
    """
    A network's latches and events, of which it keeps only the ones that
    something else can still use, and its outputs.
    """  #230 (line in Coconut source)

    def __init__(self) -> None:  #232 (line in Coconut source)
        self.running = False  # NOQA (setting the fields of a new object)  #233 (line in Coconut source)
        self.lock: MVar[Unit] = unIO(newMVar(()))  # NOQA (setting the fields of a new object)  #234 (line in Coconut source)
        self.latches: _WeakSet[Latch[T.Any]] = _WeakSet()  # NOQA (setting the fields of a new object)  #235 (line in Coconut source)
        self.effects: _WeakSet[Event[T.Any]] = _WeakSet()  # NOQA (setting the fields of a new object)  #236 (line in Coconut source)
        self.outputs: T.List[Event[Future[IO[T.Any]]]] = []  # NOQA (setting the fields of a new object)  #237 (line in Coconut source)
        self.later: T.List[IO[T.Any]] = []  # NOQA (setting the fields of a new object)  #238 (line in Coconut source)


    @_coconut_tco  #240 (line in Coconut source)
    def advance(self, inputs: T.Any, starting: _coconut.typing.Callable[[Step], _coconut_typevar_A_4]) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, T.List[IO[T.Any]]]):  #240 (line in Coconut source)
        """Take a step: what starting gives, and the actions that have to be run now that it's over."""  #241 (line in Coconut source)

        def advancing() -> (_coconut.typing.Tuple[_coconut_typevar_A_4, T.List[IO[T.Any]]]):  #243 (line in Coconut source)
            step = Step(self, inputs)  #244 (line in Coconut source)
            started = starting(step)  #245 (line in Coconut source)
            consume((effect.at(step) for effect in list(self.effects)))  #246 (line in Coconut source)
            futures = [  #247 (line in Coconut source)
                action.x  #248 (line in Coconut source)
                for output in list(self.outputs)  #249 (line in Coconut source)
                for action in [output.at(step),] if  #250 (line in Coconut source)
                (isinstance)(action, Just)]  #251 (line in Coconut source)
            (  #253 (line in Coconut source)
                (consume)(  #256 (line in Coconut source)
                (starmap)(_coconut_complex_partial(setattr, {1: "value"}, 3, ()),  #255 (line in Coconut source)
                _changes(step, (), ()))))  #254 (line in Coconut source)
            after = step.after()  #258 (line in Coconut source)
            later = list(self.later)  #259 (line in Coconut source)
            self.later.clear()  # NOQA (this is what later is for)  #260 (line in Coconut source)
            return started, later + [future.value(after) for future in futures]  #261 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(advancing, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_A_4": lambda: _coconut_typevar_A_4, "T": lambda: T, "IO": lambda: IO})  #243 (line in Coconut source)


        return _coconut_tail_call_of(unIO)(withMVar(self.lock, lambda _: IO(advancing)))  #263 (line in Coconut source)


    def remember(self, latch: Latch[_coconut_typevar_A_5]) -> Latch[_coconut_typevar_A_5]:  #265 (line in Coconut source)
        """Change a latch in each step, for as long as something uses it."""  #266 (line in Coconut source)
        self.latches.add(latch)  # NOQA (a network is mutable)  #267 (line in Coconut source)
        return latch  #268 (line in Coconut source)


    def fire(self, source: T.Any, x: T.Any) -> None:  #270 (line in Coconut source)
        """A value comes in from a source."""  #271 (line in Coconut source)
        if self.running:  #272 (line in Coconut source)
            _, actions = self.advance({source: x}, const(None))  #273 (line in Coconut source)
            consume(map(unIO, actions))  #274 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #274 (line in Coconut source)

@_coconut_tco  #277 (line in Coconut source)
def _changes(  #277 (line in Coconut source)
    step: Step,  #278 (line in Coconut source)
    seen: _coconut.typing.Sequence[Latch[T.Any]],  #279 (line in Coconut source)
    changes: _coconut.typing.Sequence[(_coconut.typing.Tuple[Latch[T.Any], T.Any])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Latch[T.Any], T.Any])]:  #280 (line in Coconut source)
    """What each latch changes to, also those that are made while that's worked out."""  #282 (line in Coconut source)
    while True:  #277 (line in Coconut source)
        latches = [  #283 (line in Coconut source)
            latch  #284 (line in Coconut source)
            for latch in list(step.network.latches)  #285 (line in Coconut source)
            if all((latch is not known for known in seen))]  #286 (line in Coconut source)
        if not latches:  #288 (line in Coconut source)
            return changes  #289 (line in Coconut source)
        found = [  #290 (line in Coconut source)
            (latch, change.x)  #291 (line in Coconut source)
            for latch in latches  #292 (line in Coconut source)
            for change in [latch.change(step),] if  #293 (line in Coconut source)
            (isinstance)(change, Just)]  #294 (line in Coconut source)
        try:  #296 (line in Coconut source)
            _coconut_tre_check_0 = _changes is _coconut_recursive_func_0  #296 (line in Coconut source)
        except _coconut.NameError:  #296 (line in Coconut source)
            _coconut_tre_check_0 = False  #296 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #296 (line in Coconut source)
            (step, seen, changes,) = (step, (*seen, *latches), (*changes, *found),)  #296 (line in Coconut source)
            continue  #296 (line in Coconut source)
        else:  #296 (line in Coconut source)
            return _coconut_tail_call_of(_changes)(step, (*seen, *latches), (*changes, *found))  #296 (line in Coconut source)
        return None  #277 (line in Coconut source)





_coconut_recursive_func_0 = _changes  #277 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changes)  #277 (line in Coconut source)


# Moments:
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #302 (line in Coconut source)
if TYPE_CHECKING:  #302 (line in Coconut source)
    class _coconut_data_fields_Moment(_coconut.typing.Tuple['ReaderT[Step, IO, _coconut_typevar_A_6]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #302 (line in Coconut source)
        __match_args__ = ('unMoment',)  #302 (line in Coconut source)
        def __new__(cls, unMoment: 'ReaderT[Step, IO, _coconut_typevar_A_6]'):  #302 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #302 (line in Coconut source)
        @_coconut.property  #302 (line in Coconut source)
        def unMoment(self) -> 'ReaderT[Step, IO, _coconut_typevar_A_6]':  #302 (line in Coconut source)
            raise _coconut.NotImplementedError()  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    class _coconut_data_fields_Moment(_coconut.NamedTuple("Moment", [("unMoment", 'ReaderT[Step, IO, _coconut_typevar_A_6]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #302 (line in Coconut source)
        __slots__ = ()  #302 (line in Coconut source)
class Moment(_coconut_data_fields_Moment[_coconut_typevar_A_6], MonadNewtype[_coconut_typevar_A_6], _coconut.typing.Generic[_coconut_typevar_A_6]):  #302 (line in Coconut source)
    """
    newtype Moment a
    -- something to do at some moment, when behaviors have values, and events
    --  can be remembered from. Haskell has MomentIO too, for those with
    --  effects; here they're the same
    """  #308 (line in Coconut source)

    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ('unMoment',)  #302 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #302 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #302 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        unMoment: ReaderT[Step, IO, _coconut_typevar_A_6]  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #302 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unMoment,) = _coconut.data_field_getters(1)  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #302 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #302 (line in Coconut source)
        __iter_getitem__ = None  #302 (line in Coconut source)

    @staticmethod  #310 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    def __mfix__(func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> Moment[T.Any]:  #311 (line in Coconut source)
        return _coconut_tail_call_of(atStep)(  #311 (line in Coconut source)
            lambda step: unIO(mfix(lambda again: runMoment(asMoment(func(again)), step))))  #312 (line in Coconut source)


    @staticmethod  #315 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def __mempty__() -> Moment[T.Any]:  #316 (line in Coconut source)
        return _coconut_tail_call_of(Moment.__pure__)(mempty)  #316 (line in Coconut source)


    @_coconut_tco  #318 (line in Coconut source)
    def __mappend__(self, other: Moment[T.Any]) -> Moment[T.Any]:  #318 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #318 (line in Coconut source)
            mappend, self, other)  #319 (line in Coconut source)


    #: newtype MomentIO a -- a Moment, which can have effects here too

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unMoment',))  #318 (line in Coconut source)

MomentIO = Moment  #324 (line in Coconut source)


_nullMoment: Moment[T.Any] = Moment.__pure__(None)  #327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #327 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def asMoment(m: T.Any) -> Moment[T.Any]:  #330 (line in Coconut source)
    """Resolves placeholders like pure(x) and liftIO(io) to Moment."""  #331 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullMoment)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asMoment)  #330 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #335 (line in Coconut source)

def atStep(func: _coconut.typing.Callable[[Step], _coconut_typevar_A_7]) -> Moment[_coconut_typevar_A_7]:  #335 (line in Coconut source)
    """A Moment from what it does with the step that it's in."""  #336 (line in Coconut source)
    return Moment(ReaderT(lambda step: IO(lambda: func(step))))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atStep)  #335 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def runMoment(m: Moment[_coconut_typevar_A_8], step: Step) -> IO[_coconut_typevar_A_8]:  #340 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(  #340 (line in Coconut source)
        asMoment(m).unMoment, step)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMoment)  #340 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #346 (line in Coconut source)
def newLatch(value: _coconut_typevar_A_9, change: _coconut.typing.Callable[[Step], Maybe[_coconut_typevar_A_9]]) -> Moment[Latch[_coconut_typevar_A_9]]:  #345 (line in Coconut source)
    """Something for the network to remember, from its value and how it changes."""  #346 (line in Coconut source)
    return _coconut_tail_call_of(atStep)(lambda step: step.network.remember(Latch(value, change)))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newLatch)  #345 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def liftMoment(m: Moment[_coconut_typevar_A_10]) -> T.Any:  #350 (line in Coconut source)
    """
    liftMoment :: MonadMoment m => Moment a -> m a
    -- what's made from moments (stepper, accumE, ...) is a Moment here, so
    --  this is for monad transformers over it
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(lift)(m)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftMoment)  #350 (line in Coconut source)


__all__ = [  #359 (line in Coconut source)
    "Event",  #360 (line in Coconut source)
    "Behavior",  #361 (line in Coconut source)
    "Moment",  #362 (line in Coconut source)
    "MomentIO",  #363 (line in Coconut source)
    "Future",  #364 (line in Coconut source)
    "liftMoment"]  #365 (line in Coconut source)
