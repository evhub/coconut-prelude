#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x21659600

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/FRP/Yampa/Task.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
FRP.Yampa.Task: things that go on for a while, one after the other, in do notation.

    @do
    async def blinking() -> Task[T.Any, str, T.Any]:
        await sleepT(1, "on")
        await sleepT(0.5, "off")
        return blinking()

    runTask_(blinking())    # the signal function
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude import either  #15 (line in Coconut source)
from prelude import Either  #15 (line in Coconut source)
from prelude import Just  #15 (line in Coconut source)
from prelude import Left  #15 (line in Coconut source)
from prelude import Maybe  #15 (line in Coconut source)
from prelude import nothing  #15 (line in Coconut source)
from prelude import Right  #15 (line in Coconut source)
from prelude.base.classes import Monadic  #16 (line in Coconut source)
from prelude.Control.Arrow import fanout  #17 (line in Coconut source)
from prelude.Control.Arrow import first  #17 (line in Coconut source)
from prelude.Control.Category import andThen  #18 (line in Coconut source)
from prelude.FRP.Yampa.Basic import constant  #19 (line in Coconut source)
from prelude.FRP.Yampa.Event import lMerge  #20 (line in Coconut source)
from prelude.FRP.Yampa.Event import MaybeEvent  #20 (line in Coconut source)
from prelude.FRP.Yampa.EventS import after  #21 (line in Coconut source)
from prelude.FRP.Yampa.EventS import edgeBy  #21 (line in Coconut source)
from prelude.FRP.Yampa.EventS import never  #21 (line in Coconut source)
from prelude.FRP.Yampa.EventS import snap  #21 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import AnySF  #22 (line in Coconut source)
from prelude.FRP.Yampa.InternalCore import SF  #22 (line in Coconut source)
from prelude.FRP.Yampa.Switches import switch  #23 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_Task(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_C_0], SF[_coconut_typevar_A_0, T.Any]]], SF[_coconut_typevar_A_0, T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_0]):  #26 (line in Coconut source)
        __match_args__ = ('unTask',)  #26 (line in Coconut source)
        def __new__(cls, unTask: '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_C_0], SF[_coconut_typevar_A_0, T.Any]]], SF[_coconut_typevar_A_0, T.Any]]') -> 'Task[_coconut_typevar_A_0, _coconut.typing.Any, _coconut_typevar_C_0]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def unTask(self) -> '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_C_0], SF[_coconut_typevar_A_0, T.Any]]], SF[_coconut_typevar_A_0, T.Any]]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_Task(_coconut.NamedTuple("Task", [("unTask", '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_C_0], SF[_coconut_typevar_A_0, T.Any]]], SF[_coconut_typevar_A_0, T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class Task(_coconut_data_fields_Task[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_0], Monadic[_coconut_typevar_C_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_0]):  #26 (line in Coconut source)
    """
    newtype Task a b c
    -- a signal function from a to b that ends with a c, and a Monad: what's
    --  after it starts then
    """  #31 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('unTask',)  #26 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        unTask: _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_C_0], SF[_coconut_typevar_A_0, T.Any]]], SF[_coconut_typevar_A_0, T.Any]]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTask,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #26 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #26 (line in Coconut source)
        __iter_getitem__ = None  #26 (line in Coconut source)

    @staticmethod  #32 (line in Coconut source)
    def __pure__(x: _coconut_typevar_X_0) -> Task[T.Any, T.Any, _coconut_typevar_X_0]:  #33 (line in Coconut source)
        return Task(lambda k: k(x))  #33 (line in Coconut source)


    def __fmap__(  #35 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_C_0], _coconut_typevar_X_1]) -> Task[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_X_1]:  #36 (line in Coconut source)
        return Task(  #35 (line in Coconut source)
            lambda k: self.unTask(lambda x: k(func(x))))  #36 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_C_0], Task[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_X_2]]) -> Task[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_X_2]:  #39 (line in Coconut source)
        return Task(lambda k: self.unTask(lambda x: func(x).unTask(k)))  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTask',))  #40 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #43 (line in Coconut source)

def mkTask(sf: AnySF[_coconut_typevar_A_1, (_coconut.typing.Tuple[_coconut_typevar_B_1, MaybeEvent[_coconut_typevar_C_1]])]) -> Task[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_C_1]:  #43 (line in Coconut source)
    """
    mkTask :: SF a (b, Event c) -> Task a b c
    -- goes on until the event
    """  #47 (line in Coconut source)
    return Task(lambda k: switch((andThen)(sf, first(Left)), k))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkTask)  #43 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def runTask(task: Task[_coconut_typevar_A_2, _coconut_typevar_B_2, _coconut_typevar_C_2]) -> SF[_coconut_typevar_A_2, Either[_coconut_typevar_B_2, _coconut_typevar_C_2]]:  #51 (line in Coconut source)
    """
    runTask :: Task a b c -> SF a (Either b c)
    -- gives Left while it goes on, and Right with its result from then on
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(task.unTask)(lambda x: constant(Right(x)))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTask)  #51 (line in Coconut source)


def _still_going(_: T.Any) -> T.Any:  #59 (line in Coconut source)
    raise ValueError("runTask_: Task terminated!")  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_still_going)  #59 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def runTask_(task: Task[_coconut_typevar_A_3, _coconut_typevar_B_3, T.Any]) -> SF[_coconut_typevar_A_3, _coconut_typevar_B_3]:  #63 (line in Coconut source)
    """
    runTask_ :: Task a b c -> SF a b
    -- one that never ends
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of((andThen))(runTask(task), _coconut_partial(either, ident, _still_going))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTask_)  #63 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def taskToSF(task: Task[_coconut_typevar_A_4, _coconut_typevar_B_4, _coconut_typevar_C_3]) -> SF[_coconut_typevar_A_4, (_coconut.typing.Tuple[_coconut_typevar_B_4, MaybeEvent[_coconut_typevar_C_3]])]:  #71 (line in Coconut source)
    """
    taskToSF :: Task a b c -> SF a (b, Event c)
    -- its output, with an event when it ends (its output from then on is its
    --  last one)
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of((andThen))(runTask(task), fanout(SF(_coconut_partial(_last_left, None, 0)), edgeBy(_ending, Left(()))))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taskToSF)  #71 (line in Coconut source)


def _last_left(last: T.Any, _: float, e: Either[T.Any, T.Any]) -> T.Any:  #80 (line in Coconut source)
    y = e.x if (isinstance)(e, Left) else last  #81 (line in Coconut source)
    return (y, _coconut_partial(_last_left, y))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_left)  #80 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def _ending(before: Either[T.Any, T.Any], now: Either[T.Any, T.Any]) -> Maybe[T.Any]:  #85 (line in Coconut source)
    if (isinstance)(before, Left) and (isinstance)(now, Right):  #86 (line in Coconut source)
        return _coconut_tail_call_of(Just)(now.x)  #86 (line in Coconut source)
    return nothing  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ending)  #85 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def constT(y: _coconut_typevar_B_5) -> Task[T.Any, _coconut_typevar_B_5, T.Any]:  #89 (line in Coconut source)
    """
    constT :: b -> Task a b c
    -- never ends
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(mkTask)(fanout(constant(y), never))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constT)  #89 (line in Coconut source)


_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def sleepT(wait: float, y: _coconut_typevar_B_6) -> Task[T.Any, _coconut_typevar_B_6, (_coconut.typing.Tuple[()])]:  #97 (line in Coconut source)
    """
    sleepT :: Time -> b -> Task a b ()
    -- y, for that long
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(mkTask)(fanout(constant(y), after(wait, ())))  #102 (line in Coconut source)


#: snapT :: Task a b a
#: -- the input as it is now
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sleepT)  #97 (line in Coconut source)


snapT: Task[T.Any, T.Any, T.Any] = mkTask(fanout(constant(None), snap))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def timeOut(task: Task[_coconut_typevar_A_5, _coconut_typevar_B_7, _coconut_typevar_C_4], wait: float) -> Task[_coconut_typevar_A_5, _coconut_typevar_B_7, Maybe[_coconut_typevar_C_4]]:  #110 (line in Coconut source)
    """
    timeOut :: Task a b c -> Time -> Task a b (Maybe c)
    -- Nothing if it hasn't ended by then
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_until_either)(task, after(wait, ()), Just, const(nothing))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOut)  #110 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def abortWhen(  #118 (line in Coconut source)
    task: Task[_coconut_typevar_A_6, _coconut_typevar_B_8, _coconut_typevar_C_5],  #119 (line in Coconut source)
    events: AnySF[_coconut_typevar_A_6, MaybeEvent[_coconut_typevar_D_0]]  #120 (line in Coconut source)
    ) -> Task[_coconut_typevar_A_6, _coconut_typevar_B_8, Either[_coconut_typevar_C_5, _coconut_typevar_D_0]]:  #121 (line in Coconut source)
    """
    abortWhen :: Task a b c -> SF a (Event d) -> Task a b (Either c d)
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_until_either)(task, events, Left, Right)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abortWhen)  #118 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _until_either(  #128 (line in Coconut source)
    task: T.Any,  #129 (line in Coconut source)
    events: T.Any,  #130 (line in Coconut source)
    ended: T.Any,  #131 (line in Coconut source)
    stopped: T.Any  #132 (line in Coconut source)
    ) -> Task[T.Any, T.Any, T.Any]:  #133 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #134 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        if TYPE_CHECKING:  #134 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #134 (line in Coconut source)
            _coconut_match_set_name_end = _coconut.unmatched  #134 (line in Coconut source)
            _coconut_match_set_name_event_ = _coconut.unmatched  #134 (line in Coconut source)
            y = _coconut.unmatched  #134 (line in Coconut source)
            end = _coconut.unmatched  #134 (line in Coconut source)
            event_ = _coconut.unmatched  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (((y, end), event_))', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #134 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (((y, end), event_))', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_temp_0[0]  #134 (line in Coconut source)
        _coconut_match_set_name_event_ = _coconut_match_temp_0[1]  #134 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (((y, end), event_))', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_1[0]  #134 (line in Coconut source)
        _coconut_match_set_name_end = _coconut_match_temp_1[1]  #134 (line in Coconut source)
        if _coconut_match_kwargs:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (((y, end), event_))', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)
        y = _coconut_match_set_name_y  #134 (line in Coconut source)
        end = _coconut_match_set_name_end  #134 (line in Coconut source)
        event_ = _coconut_match_set_name_event_  #134 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #134 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((y, end), event_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)
        return (y, (lMerge)(end.__fmap__(ended), event_.__fmap__(stopped)))  #136 (line in Coconut source)

    return _coconut_tail_call_of(mkTask)((andThen)(fanout(taskToSF(task), events), (_coconut_lambda_0)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_either)  #128 (line in Coconut source)


__all__ = [  #141 (line in Coconut source)
    "Task",  #142 (line in Coconut source)
    "mkTask",  #143 (line in Coconut source)
    "runTask",  #144 (line in Coconut source)
    "runTask_",  #145 (line in Coconut source)
    "taskToSF",  #146 (line in Coconut source)
    "constT",  #147 (line in Coconut source)
    "sleepT",  #148 (line in Coconut source)
    "snapT",  #149 (line in Coconut source)
    "timeOut",  #150 (line in Coconut source)
    "abortWhen"]  #151 (line in Coconut source)
