#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf6e48694

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Data/Active.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Active (the active package): values that change over time, for an era or
always.

    d = fmap(t => t * t, stretch(2, ui))
    simulate(2, d) == [0, 0.0625, 0.25, 0.5625, 1]
    movie([ui, backwards(ui), pure(3)])

Times and durations are plain numbers here.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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

from fractions import Fraction  #14 (line in Coconut source)

from prelude.base.classes import Mempty  #16 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    Time = _coconut.TypeAliasType("Time", 'float')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Time = _coconut_type_alias('Time', 'float', _coconut.globals())  #21 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Duration = _coconut.TypeAliasType("Duration", 'float')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Duration = _coconut_type_alias('Duration', 'float', _coconut.globals())  #22 (line in Coconut source)


#: toTime, fromTime, toDuration, fromDuration :: n -> n
#: -- which aren't newtypes here
toTime = ident  #26 (line in Coconut source)
fromTime = ident  #27 (line in Coconut source)
toDuration = ident  #28 (line in Coconut source)
fromDuration = ident  #29 (line in Coconut source)


class Era(_coconut.typing.NamedTuple("Era", [("start", 'Time'), ("end", 'Time')])):  #32 (line in Coconut source)
    """
    newtype Era n = Era (Min (Time n), Max (Time n))
    -- <> is from the start of the first one to the end of the last
    """  #36 (line in Coconut source)

    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('start', 'end')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        start: Time  #32 (line in Coconut source)
        end: Time  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __mappend__(self, other: Era) -> Era:  #38 (line in Coconut source)
        return Era(min(self.start, other.start), max(self.end, other.end))  #38 (line in Coconut source)


#: mkEra :: Time n -> Time n -> Era n

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #38 (line in Coconut source)

mkEra = Era  #42 (line in Coconut source)


def start(era: Era) -> Time:  #45 (line in Coconut source)
    """
    start :: Era n -> Time n
    """  #48 (line in Coconut source)
    return era.start  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(start)  #45 (line in Coconut source)


def end(era: Era) -> Time:  #52 (line in Coconut source)
    """
    end :: Era n -> Time n
    """  #55 (line in Coconut source)
    return era.end  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(end)  #52 (line in Coconut source)


def duration(era: Era) -> Duration:  #59 (line in Coconut source)
    """
    duration :: Num n => Era n -> Duration n
    """  #62 (line in Coconut source)
    return era.end - era.start  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duration)  #59 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #72 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    class _coconut_data_fields_Dynamic(_coconut.typing.Tuple['Era', '_coconut.typing.Callable[[Time], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
        __match_args__ = ('era', 'runDynamic')  #66 (line in Coconut source)
        def __new__(cls, era: 'Era', runDynamic: '_coconut.typing.Callable[[Time], _coconut_typevar_A_0]'):  #66 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def era(self) -> 'Era':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def runDynamic(self) -> '_coconut.typing.Callable[[Time], _coconut_typevar_A_0]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    class _coconut_data_fields_Dynamic(_coconut.typing.NamedTuple("Dynamic", [("era", 'Era'), ("runDynamic", '_coconut.typing.Callable[[Time], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
        __slots__ = ()  #66 (line in Coconut source)
class Dynamic(_coconut_data_fields_Dynamic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
    """
    data Dynamic a = Dynamic { era :: Era Rational, runDynamic :: Time Rational -> a }
    -- also a value before and after its era, whatever that may be
    """  #70 (line in Coconut source)

    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('era', 'runDynamic')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        era: Era  #66 (line in Coconut source)
        runDynamic: _coconut.typing.Callable[[Time], _coconut_typevar_A_0]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (era, runDynamic,) = _coconut.data_field_getters(2)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Dynamic[_coconut_typevar_B_0]:  #72 (line in Coconut source)
        return Dynamic(self.era, _coconut_forward_compose(self.runDynamic, func))  #72 (line in Coconut source)


    def __mappend__(self, other: Dynamic[T.Any]) -> Dynamic[T.Any]:  #74 (line in Coconut source)
        return Dynamic((_coconut_op_U3c_U3e)(self.era, other.era), lambda t: (_coconut_op_U3c_U3e)(self.runDynamic(t), other.runDynamic(t)))  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('era', 'runDynamic'))  #75 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #78 (line in Coconut source)

def mkDynamic(start: Time, end: Time, func: _coconut.typing.Callable[[Time], _coconut_typevar_A_1]) -> Dynamic[_coconut_typevar_A_1]:  #78 (line in Coconut source)
    """
    mkDynamic :: Time Rational -> Time Rational -> (Time Rational -> a) -> Dynamic a
    """  #81 (line in Coconut source)
    return Dynamic(Era(start, end), func)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkDynamic)  #78 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def onDynamic(func: _coconut.typing.Callable[[Time, Time, _coconut.typing.Callable[[Time], _coconut_typevar_A_2]], _coconut_typevar_B_1], d: Dynamic[_coconut_typevar_A_2]) -> _coconut_typevar_B_1:  #85 (line in Coconut source)
    """
    onDynamic :: (Time Rational -> Time Rational -> (Time Rational -> a) -> b) -> Dynamic a -> b
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(func)(d.era.start, d.era.end, d.runDynamic)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onDynamic)  #85 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def shiftDynamic(by: Duration, d: Dynamic[_coconut_typevar_A_3]) -> Dynamic[_coconut_typevar_A_3]:  #92 (line in Coconut source)
    """
    shiftDynamic :: Duration Rational -> Dynamic a -> Dynamic a
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(mkDynamic)(d.era.start + by, d.era.end + by, lambda t: d.runDynamic(t - by))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftDynamic)  #92 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #114 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Active: 'Active[_coconut.typing.Any]'  #99 (line in Coconut source)
class _coconut_union_Active(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_4]):  #99 (line in Coconut source)
    """
    newtype Active a
    -- always the same, or a Dynamic. An Applicative, and a Monoid if its
    --  values are one, which joins what's there at the same time.
    """  #104 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Active[_coconut.typing.Any]], ...]]'  #99 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Active[_coconut.typing.Any]]]'  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        _coconut_union_variants = ('_Constant', '_Changing')  #99 (line in Coconut source)

    if TYPE_CHECKING:  #108 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[_Constant[_coconut_typevar_A_4], _Changing[_coconut_typevar_A_4]], func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2]) -> Active[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #108 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[_Constant[_coconut_typevar_A_4], _Changing[_coconut_typevar_A_4]], func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            if _coconut.isinstance(self, _Constant) or _coconut.isinstance(self, _Changing):  #108 (line in Coconut source)
                pass  #108 (line in Coconut source)
            else:  #108 (line in Coconut source)
                _coconut.match_must_be_total(self)  #108 (line in Coconut source)

    else:  #108 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #108 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #108 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #108 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #108 (line in Coconut source)
            if not _coconut_match_check_0:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
                if TYPE_CHECKING:  #110 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #110 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #110 (line in Coconut source)
                    x = _coconut_sentinel  #110 (line in Coconut source)
                    func = _coconut_sentinel  #110 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #110 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, _Constant):  #110 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Constant and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _Constant, '_Constant', 1)  #110 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #110 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #110 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_0 = True  #110 (line in Coconut source)
                if _coconut_match_check_0:  #110 (line in Coconut source)
                    x = _coconut_match_set_name_x  #110 (line in Coconut source)
                    func = _coconut_match_set_name_func  #110 (line in Coconut source)

                    return _Constant(func(x))  #110 (line in Coconut source)

            if not _coconut_match_check_0:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
                if TYPE_CHECKING:  #111 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #111 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #111 (line in Coconut source)
                    d = _coconut_sentinel  #111 (line in Coconut source)
                    func = _coconut_sentinel  #111 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #111 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, _Changing):  #111 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Changing and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, _Changing, '_Changing', 1)  #111 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #111 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #111 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_5[0]  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_match_check_0:  #111 (line in Coconut source)
                    d = _coconut_match_set_name_d  #111 (line in Coconut source)
                    func = _coconut_match_set_name_func  #111 (line in Coconut source)

                    return _Changing(d.__fmap__(func))  #111 (line in Coconut source)


            if _coconut_match_check_0 is False:  #108 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)




    @staticmethod  #113 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_3) -> Active[_coconut_typevar_B_3]:  #114 (line in Coconut source)
        return _Constant(x)  #114 (line in Coconut source)


    @_coconut_tco  #116 (line in Coconut source)
    def __ap__(self: _coconut.typing.Union[_Constant[_coconut_typevar_A_4], _Changing[_coconut_typevar_A_4]], other: Active[T.Any]) -> Active[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
        return _coconut_tail_call_of(_together)(lambda f, x: f(x), self, other)  #116 (line in Coconut source)


    @_coconut_tco  #118 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[_Constant[_coconut_typevar_A_4], _Changing[_coconut_typevar_A_4]], other: Active[T.Any]) -> Active[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
        return _coconut_tail_call_of(_together)((_coconut_op_U3c_U3e), self, other)  #118 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #99 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Active'))(_coconut_union_Active)  #99 (line in Coconut source)
if TYPE_CHECKING:  #105 (line in Coconut source)
    class _coconut_data_fields__Constant(_coconut.typing.Tuple['_coconut_typevar_A_4'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #105 (line in Coconut source)
        __match_args__ = ('value',)  #105 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_4'):  #105 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #105 (line in Coconut source)
        @_coconut.property  #105 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_4':  #105 (line in Coconut source)
            raise _coconut.NotImplementedError()  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    class _coconut_data_fields__Constant(_coconut.typing.NamedTuple("_Constant", [("value", '_coconut_typevar_A_4')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #105 (line in Coconut source)
        __slots__ = ()  #105 (line in Coconut source)
class _Constant(_coconut_union_Active[_coconut_typevar_A_4], _coconut_data_fields__Constant[_coconut_typevar_A_4], _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('value',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        value: _coconut_typevar_A_4  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #105 (line in Coconut source)
if TYPE_CHECKING:  #106 (line in Coconut source)
    class _coconut_data_fields__Changing(_coconut.typing.Tuple['Dynamic[_coconut_typevar_A_4]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #106 (line in Coconut source)
        __match_args__ = ('value',)  #106 (line in Coconut source)
        def __new__(cls, value: 'Dynamic[_coconut_typevar_A_4]'):  #106 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #106 (line in Coconut source)
        @_coconut.property  #106 (line in Coconut source)
        def value(self) -> 'Dynamic[_coconut_typevar_A_4]':  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    class _coconut_data_fields__Changing(_coconut.typing.NamedTuple("_Changing", [("value", 'Dynamic[_coconut_typevar_A_4]')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #106 (line in Coconut source)
        __slots__ = ()  #106 (line in Coconut source)
class _Changing(_coconut_union_Active[_coconut_typevar_A_4], _coconut_data_fields__Changing[_coconut_typevar_A_4], _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('value',)  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        value: Dynamic[_coconut_typevar_A_4]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #106 (line in Coconut source)
if TYPE_CHECKING:  #99 (line in Coconut source)
    Active = _coconut.typing.Union[_Constant[_coconut_typevar_A_4], _Changing[_coconut_typevar_A_4]]  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _coconut_union_Active.__union_variants__ = (_Constant, _Changing)  #99 (line in Coconut source)
    _coconut_union_Active.__union__ = _coconut_union_Active  #99 (line in Coconut source)
    Active = _coconut_union_Active  #99 (line in Coconut source)

if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def _together(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: Active[T.Any], y: Active[T.Any]) -> Active[T.Any]:  #121 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #121 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: Active[T.Any], y: Active[T.Any]) -> None:  #121 (line in Coconut source)
        if _coconut.isinstance(x, _Constant):  #121 (line in Coconut source)
            pass  #121 (line in Coconut source)
        elif _coconut.isinstance(x, _Changing):  #121 (line in Coconut source)
            _coconut.match_unhandled(x)  #121 (line in Coconut source)
            if _coconut.isinstance(y, _Constant) or _coconut.isinstance(y, _Changing):  #121 (line in Coconut source)
                pass  #121 (line in Coconut source)
            else:  #121 (line in Coconut source)
                _coconut.match_must_be_total(y)  #121 (line in Coconut source)
        else:  #121 (line in Coconut source)
            _coconut.match_unhandled(x)  #121 (line in Coconut source)
            if _coconut.isinstance(y, _Constant):  #121 (line in Coconut source)
                pass  #121 (line in Coconut source)
            else:  #121 (line in Coconut source)
                _coconut.match_must_be_total(y)  #121 (line in Coconut source)

else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 func, x, y', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'Active[T.Any]', "y": 'Active[T.Any]', "return": 'Active[T.Any]'})  #122 (line in Coconut source)
    def _together(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #121 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #123 (line in Coconut source)
                func = _coconut_sentinel  #123 (line in Coconut source)
                x = _coconut_sentinel  #123 (line in Coconut source)
                y = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #123 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Constant):  #123 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Constant and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, _Constant, '_Constant', 1)  #123 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_7  #123 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                func = _coconut_match_set_name_func  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)
                y = _coconut_match_set_name_y  #123 (line in Coconut source)

                return _coconut_tail_call_of(y.__fmap__)(_coconut_partial(func, x))  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #124 (line in Coconut source)
                func = _coconut_sentinel  #124 (line in Coconut source)
                x = _coconut_sentinel  #124 (line in Coconut source)
                y = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #124 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _Constant):  #124 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Constant and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, _Constant, '_Constant', 1)  #124 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_10[0]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                func = _coconut_match_set_name_func  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)
                y = _coconut_match_set_name_y  #124 (line in Coconut source)

                return _coconut_tail_call_of(x.__fmap__)(_coconut_complex_partial(func, {1: y}, 2, ()))  #124 (line in Coconut source)

        if not _coconut_match_check_1:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #125 (line in Coconut source)
                func = _coconut_sentinel  #125 (line in Coconut source)
                x = _coconut_sentinel  #125 (line in Coconut source)
                y = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #125 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #125 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #125 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_11, _Changing)) and (_coconut.isinstance(_coconut_match_temp_12, _Changing)):  #125 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Changing and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, _Changing, '_Changing', 1)  #125 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Changing and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, _Changing, '_Changing', 1)  #125 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #125 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #125 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_14[0]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_match_check_1:  #125 (line in Coconut source)
                func = _coconut_match_set_name_func  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)
                y = _coconut_match_set_name_y  #125 (line in Coconut source)

                return _Changing(Dynamic((_coconut_op_U3c_U3e)(x.era, y.era), lambda t: func(x.runDynamic(t), y.runDynamic(t))))  #126 (line in Coconut source)



        if _coconut_match_check_1 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _together:', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #129 (line in Coconut source)

def fromDynamic(d: Dynamic[_coconut_typevar_A_5]) -> Active[_coconut_typevar_A_5]:  #129 (line in Coconut source)
    """
    fromDynamic :: Dynamic a -> Active a
    """  #132 (line in Coconut source)
    return _Changing(d)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDynamic)  #129 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #136 (line in Coconut source)

def mkActive(start: Time, end: Time, func: _coconut.typing.Callable[[Time], _coconut_typevar_A_6]) -> Active[_coconut_typevar_A_6]:  #136 (line in Coconut source)
    """
    mkActive :: Time Rational -> Time Rational -> (Time Rational -> a) -> Active a
    """  #139 (line in Coconut source)
    return _Changing(mkDynamic(start, end, func))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkActive)  #136 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #143 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def onActive(constant: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_4], dynamic: _coconut.typing.Callable[[Dynamic[_coconut_typevar_A_7]], _coconut_typevar_B_4], a: Active[_coconut_typevar_A_7]) -> _coconut_typevar_B_4:  #143 (line in Coconut source)
        """
    onActive :: (a -> b) -> (Dynamic a -> b) -> Active a -> b
    """  #143 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #143 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(constant: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_4], dynamic: _coconut.typing.Callable[[Dynamic[_coconut_typevar_A_7]], _coconut_typevar_B_4], a: Active[_coconut_typevar_A_7]) -> None:  #143 (line in Coconut source)
        if _coconut.isinstance(a, _Constant) or _coconut.isinstance(a, _Changing):  #143 (line in Coconut source)
            pass  #143 (line in Coconut source)
        else:  #143 (line in Coconut source)
            _coconut.match_must_be_total(a)  #143 (line in Coconut source)

else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('3 constant, dynamic, a')  #146 (line in Coconut source)
    def onActive(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        """
    onActive :: (a -> b) -> (Dynamic a -> b) -> Active a -> b
    """  #143 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #143 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_2:  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_set_name_constant = _coconut_sentinel  #148 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #148 (line in Coconut source)
                constant = _coconut_sentinel  #148 (line in Coconut source)
                x = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("constant" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_constant = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _Constant):  #148 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Constant and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, _Constant, '_Constant', 1)  #148 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #148 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_2 = True  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)
                constant = _coconut_match_set_name_constant  #148 (line in Coconut source)
                x = _coconut_match_set_name_x  #148 (line in Coconut source)

                return _coconut_tail_call_of(constant)(x)  #148 (line in Coconut source)

        if not _coconut_match_check_2:  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #149 (line in Coconut source)
                _coconut_match_set_name_dynamic = _coconut_sentinel  #149 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #149 (line in Coconut source)
                dynamic = _coconut_sentinel  #149 (line in Coconut source)
                d = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("dynamic" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                _coconut_match_set_name_dynamic = _coconut_match_args[1]  #149 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, _Changing):  #149 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Changing and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, _Changing, '_Changing', 1)  #149 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_18[0]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                dynamic = _coconut_match_set_name_dynamic  #149 (line in Coconut source)
                d = _coconut_match_set_name_d  #149 (line in Coconut source)

                return _coconut_tail_call_of(dynamic)(d)  #149 (line in Coconut source)



        if _coconut_match_check_2 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def onActive[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




if TYPE_CHECKING:  #152 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #152 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #152 (line in Coconut source)
    def modActive(constant: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_5], dynamic: _coconut.typing.Callable[[Dynamic[_coconut_typevar_A_8]], Dynamic[_coconut_typevar_B_5]], a: Active[_coconut_typevar_A_8]) -> Active[_coconut_typevar_B_5]:  #152 (line in Coconut source)
        """
    modActive :: (a -> b) -> (Dynamic a -> Dynamic b) -> Active a -> Active b
    """  #152 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #152 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(constant: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_5], dynamic: _coconut.typing.Callable[[Dynamic[_coconut_typevar_A_8]], Dynamic[_coconut_typevar_B_5]], a: Active[_coconut_typevar_A_8]) -> None:  #152 (line in Coconut source)
        if _coconut.isinstance(a, _Constant) or _coconut.isinstance(a, _Changing):  #152 (line in Coconut source)
            pass  #152 (line in Coconut source)
        else:  #152 (line in Coconut source)
            _coconut.match_must_be_total(a)  #152 (line in Coconut source)

else:  #152 (line in Coconut source)
    @_coconut_match_params('3 constant, dynamic, a')  #152 (line in Coconut source)
    def modActive(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
        """
    modActive :: (a -> b) -> (Dynamic a -> Dynamic b) -> Active a -> Active b
    """  #152 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #152 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        if not _coconut_match_check_3:  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_set_name_constant = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #157 (line in Coconut source)
                constant = _coconut_sentinel  #157 (line in Coconut source)
                x = _coconut_sentinel  #157 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("constant" not in _coconut_match_kwargs):  #157 (line in Coconut source)
                _coconut_match_set_name_constant = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, _Constant):  #157 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Constant and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, _Constant, '_Constant', 1)  #157 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_3 = True  #157 (line in Coconut source)
            if _coconut_match_check_3:  #157 (line in Coconut source)
                constant = _coconut_match_set_name_constant  #157 (line in Coconut source)
                x = _coconut_match_set_name_x  #157 (line in Coconut source)

                return _Constant(constant(x))  #157 (line in Coconut source)

        if not _coconut_match_check_3:  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                _coconut_match_set_name_dynamic = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #158 (line in Coconut source)
                dynamic = _coconut_sentinel  #158 (line in Coconut source)
                d = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("dynamic" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                _coconut_match_set_name_dynamic = _coconut_match_args[1]  #158 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _Changing):  #158 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _Changing and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, _Changing, '_Changing', 1)  #158 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_22[0]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_3 = True  #158 (line in Coconut source)
            if _coconut_match_check_3:  #158 (line in Coconut source)
                dynamic = _coconut_match_set_name_dynamic  #158 (line in Coconut source)
                d = _coconut_match_set_name_d  #158 (line in Coconut source)

                return _Changing(dynamic(d))  #158 (line in Coconut source)



        if _coconut_match_check_3 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def modActive[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)




_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def runActive(a: Active[_coconut_typevar_A_9], t: Time) -> _coconut_typevar_A_9:  #161 (line in Coconut source)
    """
    runActive :: Active a -> Time Rational -> a
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(onActive)(ident, _coconut.operator.methodcaller("runDynamic", t), a)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runActive)  #161 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def activeStart(a: Active[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #168 (line in Coconut source)
    """
    activeStart :: Active a -> a
    -- its value at the start of its era
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(onActive)(ident, lambda d: d.runDynamic(d.era.start), a)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(activeStart)  #168 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def activeEnd(a: Active[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #176 (line in Coconut source)
    """
    activeEnd :: Active a -> a
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(onActive)(ident, lambda d: d.runDynamic(d.era.end), a)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(activeEnd)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def activeEra(a: Active[T.Any]) -> Maybe[Era]:  #183 (line in Coconut source)
    """
    activeEra :: Active a -> Maybe (Era Rational)
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(onActive)(const(nothing), _coconut_forward_compose(((lambda _coconut_obj: _coconut_obj.era) if TYPE_CHECKING else _coconut.operator.attrgetter("era")), Just), a)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(activeEra)  #183 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #190 (line in Coconut source)

def setEra(era: Era, a: Active[_coconut_typevar_A_12]) -> Active[_coconut_typevar_A_12]:  #190 (line in Coconut source)
    """
    setEra :: Era Rational -> Active a -> Active a
    """  #193 (line in Coconut source)
    return _Changing(Dynamic(era, _coconut_partial(runActive, a)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEra)  #190 (line in Coconut source)


def isConstant(a: Active[T.Any]) -> bool:  #197 (line in Coconut source)
    """
    isConstant :: Active a -> Bool
    """  #200 (line in Coconut source)
    return (isinstance)(a, _Constant)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isConstant)  #197 (line in Coconut source)


def isDynamic(a: Active[T.Any]) -> bool:  #204 (line in Coconut source)
    """
    isDynamic :: Active a -> Bool
    """  #207 (line in Coconut source)
    return (isinstance)(a, _Changing)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDynamic)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def interval(start: Time, end: Time) -> Active[Time]:  #211 (line in Coconut source)
    """
    interval :: Fractional a => Time Rational -> Time Rational -> Active a
    -- the time itself
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(mkActive)(start, end, ident)  #216 (line in Coconut source)


#: ui :: Fractional a => Active a
#: -- the unit interval
if not TYPE_CHECKING: _coconut_lazy_annotate_def(interval)  #211 (line in Coconut source)


ui = interval(0, 1)  #221 (line in Coconut source)


# changing when things happen:


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #227 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def stretch(by: float, a: Active[_coconut_typevar_A_13]) -> Active[_coconut_typevar_A_13]:  #227 (line in Coconut source)
    """
    stretch :: Rational -> Active a -> Active a
    -- makes something last longer
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(  #232 (line in Coconut source)
        ident, lambda d: mkDynamic(  #233 (line in Coconut source)
            d.era.start,  #234 (line in Coconut source)
            d.era.start + by * duration(d.era),  #235 (line in Coconut source)
            lambda t: d.runDynamic(d.era.start + (t - d.era.start) / by))  #236 (line in Coconut source)
        , a)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stretch)  #227 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    _coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def stretchTo(length: Duration, a: Active[_coconut_typevar_A_14]) -> Active[_coconut_typevar_A_14]:  #241 (line in Coconut source)
        """
    stretchTo :: Duration Rational -> Active a -> Active a
    """  #241 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    @_coconut_match_params('0 length, a', {"length": 'Duration'})  #244 (line in Coconut source)
    def stretchTo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)
        """
    stretchTo :: Duration Rational -> Active a -> Active a
    """  #241 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #241 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #241 (line in Coconut source)
        if not _coconut_match_check_4:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_sentinel  #246 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #246 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #246 (line in Coconut source)
                length = _coconut_sentinel  #246 (line in Coconut source)
                a = _coconut_sentinel  #246 (line in Coconut source)
                d = _coconut_sentinel  #246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("length" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("length")  #246 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, _Changing):  #246 (line in Coconut source)
                    _coconut_match_set_name_length = _coconut_match_temp_23  #246 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_24  #246 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _Changing and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, _Changing, '_Changing', 1)  #246 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_25[0]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_4 = True  #246 (line in Coconut source)
            if _coconut_match_check_4:  #246 (line in Coconut source)
                length = _coconut_match_set_name_length  #246 (line in Coconut source)
                a = _coconut_match_set_name_a  #246 (line in Coconut source)
                d = _coconut_match_set_name_d  #246 (line in Coconut source)
                if length > 0 and duration(d.era):  #246 (line in Coconut source)

                    return _coconut_tail_call_of(stretch)(length / duration(d.era), a)  #246 (line in Coconut source)
                else:  #246 (line in Coconut source)
                    _coconut_match_check_4 = False  #246 (line in Coconut source)

        if not _coconut_match_check_4:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #247 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #247 (line in Coconut source)
                a = _coconut_sentinel  #247 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #247 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_26  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_4 = True  #247 (line in Coconut source)
            if _coconut_match_check_4:  #247 (line in Coconut source)
                a = _coconut_match_set_name_a  #247 (line in Coconut source)

                return a  #247 (line in Coconut source)



        if _coconut_match_check_4 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def stretchTo[A]:', _coconut_match_args, _coconut_match_kwargs)  #241 (line in Coconut source)




if TYPE_CHECKING:  #250 (line in Coconut source)
    _coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    def during(a: Active[_coconut_typevar_A_15], other: Active[T.Any]) -> Active[_coconut_typevar_A_15]:  #250 (line in Coconut source)
        """
    during :: Active a -> Active a -> Active a
    -- the first one, in the second one's era
    """  #250 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #250 (line in Coconut source)
else:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    @_coconut_match_params('2 a, other', {"other": 'Active[T.Any]'})  #254 (line in Coconut source)
    def during(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
        """
    during :: Active a -> Active a -> Active a
    -- the first one, in the second one's era
    """  #250 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #250 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

        if TYPE_CHECKING:  #250 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #250 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
        if not _coconut_match_check_5:  #256 (line in Coconut source)
            if TYPE_CHECKING:  #256 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #256 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #256 (line in Coconut source)
                a = _coconut_sentinel  #256 (line in Coconut source)
                d = _coconut_sentinel  #256 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #256 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #256 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _Changing):  #256 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Changing and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, _Changing, '_Changing', 1)  #256 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #256 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_28[0]  #256 (line in Coconut source)
                        if not _coconut_match_kwargs:  #256 (line in Coconut source)
                            _coconut_match_check_5 = True  #256 (line in Coconut source)
            if _coconut_match_check_5:  #256 (line in Coconut source)
                a = _coconut_match_set_name_a  #256 (line in Coconut source)
                d = _coconut_match_set_name_d  #256 (line in Coconut source)

                return _coconut_tail_call_of(stretchTo)(duration(d.era), atTime(d.era.start, a))  #256 (line in Coconut source)

        if not _coconut_match_check_5:  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #257 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #257 (line in Coconut source)
                a = _coconut_sentinel  #257 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #257 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #257 (line in Coconut source)
                if not _coconut_match_kwargs:  #257 (line in Coconut source)
                    _coconut_match_check_5 = True  #257 (line in Coconut source)
            if _coconut_match_check_5:  #257 (line in Coconut source)
                a = _coconut_match_set_name_a  #257 (line in Coconut source)

                return a  #257 (line in Coconut source)



        if _coconut_match_check_5 is False:  #250 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def during[A]:', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)




_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def shift(by: Duration, a: Active[_coconut_typevar_A_16]) -> Active[_coconut_typevar_A_16]:  #260 (line in Coconut source)
    """
    shift :: Duration Rational -> Active a -> Active a
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(ident, _coconut_partial(shiftDynamic, by), a)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shift)  #260 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def backwards(a: Active[_coconut_typevar_A_17]) -> Active[_coconut_typevar_A_17]:  #267 (line in Coconut source)
    """
    backwards :: Active a -> Active a
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(ident, lambda d: Dynamic(d.era, lambda t: d.runDynamic(d.era.start + (d.era.end - t))), a)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backwards)  #267 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #274 (line in Coconut source)

def snapshot(t: Time, a: Active[_coconut_typevar_A_18]) -> Active[_coconut_typevar_A_18]:  #274 (line in Coconut source)
    """
    snapshot :: Time Rational -> Active a -> Active a
    -- always as it is at one time
    """  #278 (line in Coconut source)
    return _Constant(runActive(a, t))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snapshot)  #274 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def clamp(a: Active[_coconut_typevar_A_19]) -> Active[_coconut_typevar_A_19]:  #282 (line in Coconut source)
    """
    clamp :: Active a -> Active a
    -- keeps its first value before its era, and its last value afterwards
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(clampBefore)(clampAfter(a))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clamp)  #282 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #290 (line in Coconut source)
def clampBefore(a: Active[_coconut_typevar_A_20]) -> Active[_coconut_typevar_A_20]:  #290 (line in Coconut source)
    """
    clampBefore :: Active a -> Active a
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(ident, lambda d: Dynamic(d.era, lambda t: d.runDynamic(max(t, d.era.start))), a)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clampBefore)  #290 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def clampAfter(a: Active[_coconut_typevar_A_21]) -> Active[_coconut_typevar_A_21]:  #297 (line in Coconut source)
    """
    clampAfter :: Active a -> Active a
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(ident, lambda d: Dynamic(d.era, lambda t: d.runDynamic(min(t, d.era.end))), a)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clampAfter)  #297 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def trim(a: Active[T.Any]) -> Active[T.Any]:  #304 (line in Coconut source)
    """
    trim :: Monoid a => Active a -> Active a
    -- is mempty before and after its era
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(trimBefore)(trimAfter(a))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trim)  #304 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def trimBefore(a: Active[T.Any]) -> Active[T.Any]:  #312 (line in Coconut source)
    """
    trimBefore :: Monoid a => Active a -> Active a
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(ident, lambda d: Dynamic(d.era, lambda t: Mempty() if t < d.era.start else d.runDynamic(t)), a)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimBefore)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def trimAfter(a: Active[T.Any]) -> Active[T.Any]:  #319 (line in Coconut source)
    """
    trimAfter :: Monoid a => Active a -> Active a
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(ident, lambda d: Dynamic(d.era, lambda t: Mempty() if t > d.era.end else d.runDynamic(t)), a)  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimAfter)  #319 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def atTime(t: Time, a: Active[_coconut_typevar_A_22]) -> Active[_coconut_typevar_A_22]:  #326 (line in Coconut source)
    """
    atTime :: Time Rational -> Active a -> Active a
    -- shifts something so that its era starts then
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(modActive)(ident, lambda d: shiftDynamic(t - d.era.start, d), a)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atTime)  #326 (line in Coconut source)


if TYPE_CHECKING:  #334 (line in Coconut source)
    _coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #334 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    def after(a: Active[_coconut_typevar_A_23], other: Active[T.Any]) -> Active[_coconut_typevar_A_23]:  #334 (line in Coconut source)
        """
    after :: Active a -> Active a -> Active a
    -- shifts the first one so that it starts when the second one ends
    """  #334 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #334 (line in Coconut source)
else:  #334 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    @_coconut_match_params('2 a, other', {"other": 'Active[T.Any]'})  #338 (line in Coconut source)
    def after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #334 (line in Coconut source)
        """
    after :: Active a -> Active a -> Active a
    -- shifts the first one so that it starts when the second one ends
    """  #334 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #334 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #334 (line in Coconut source)

        if TYPE_CHECKING:  #334 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #334 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #334 (line in Coconut source)
        if not _coconut_match_check_6:  #340 (line in Coconut source)
            if TYPE_CHECKING:  #340 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #340 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #340 (line in Coconut source)
                a = _coconut_sentinel  #340 (line in Coconut source)
                d = _coconut_sentinel  #340 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #340 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #340 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, _Changing):  #340 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is _Changing and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, _Changing, '_Changing', 1)  #340 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #340 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_30[0]  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_6 = True  #340 (line in Coconut source)
            if _coconut_match_check_6:  #340 (line in Coconut source)
                a = _coconut_match_set_name_a  #340 (line in Coconut source)
                d = _coconut_match_set_name_d  #340 (line in Coconut source)

                return _coconut_tail_call_of(atTime)(d.era.end, a)  #340 (line in Coconut source)

        if not _coconut_match_check_6:  #341 (line in Coconut source)
            if TYPE_CHECKING:  #341 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #341 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #341 (line in Coconut source)
                a = _coconut_sentinel  #341 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #341 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #341 (line in Coconut source)
                if not _coconut_match_kwargs:  #341 (line in Coconut source)
                    _coconut_match_check_6 = True  #341 (line in Coconut source)
            if _coconut_match_check_6:  #341 (line in Coconut source)
                a = _coconut_match_set_name_a  #341 (line in Coconut source)

                return a  #341 (line in Coconut source)





        if _coconut_match_check_6 is False:  #334 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def after[A]:', _coconut_match_args, _coconut_match_kwargs)  #334 (line in Coconut source)




@_coconut_tco  #348 (line in Coconut source)
def _coconut_op_U2d_U3e_U3e(a: Active[T.Any], b: Active[T.Any]) -> Active[T.Any]:  #348 (line in Coconut source)
    """
    (->>) :: Semigroup a => Active a -> Active a -> Active a
    -- both together, where the second one starts when the first one ends
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(a, ((after)(b, a)))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U3e_U3e)  #348 (line in Coconut source)


if TYPE_CHECKING:  #356 (line in Coconut source)
    def _then(a: Active[T.Any], b: Active[T.Any]) -> Active[T.Any]:  #356 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #356 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(a: Active[T.Any], b: Active[T.Any]) -> None:  #356 (line in Coconut source)
        if _coconut.isinstance(a, _Changing):  #356 (line in Coconut source)
            pass  #356 (line in Coconut source)
        elif _coconut.isinstance(a, _Constant):  #356 (line in Coconut source)
            _coconut.match_unhandled(a)  #356 (line in Coconut source)
            if _coconut.isinstance(b, _Constant) or _coconut.isinstance(b, _Changing):  #356 (line in Coconut source)
                pass  #356 (line in Coconut source)
            else:  #356 (line in Coconut source)
                _coconut.match_must_be_total(b)  #356 (line in Coconut source)
        else:  #356 (line in Coconut source)
            _coconut.match_must_be_total(a)  #356 (line in Coconut source)

else:  #356 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'Active[T.Any]', "b": 'Active[T.Any]', "return": 'Active[T.Any]'})  #356 (line in Coconut source)
    def _then(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #356 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #356 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #356 (line in Coconut source)

        if TYPE_CHECKING:  #356 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #356 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #356 (line in Coconut source)
        if not _coconut_match_check_7:  #358 (line in Coconut source)
            if TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #358 (line in Coconut source)
                a = _coconut_sentinel  #358 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #358 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #358 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #358 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #358 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_31, _Constant)) and (_coconut.isinstance(_coconut_match_temp_32, _Constant)):  #358 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is _Constant and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, _Constant, '_Constant', 1)  #358 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _Constant and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, _Constant, '_Constant', 1)  #358 (line in Coconut source)
                    if (_coconut_match_temp_33 is not None) and (_coconut_match_temp_34 is not None):  #358 (line in Coconut source)
                        if not _coconut_match_kwargs:  #358 (line in Coconut source)
                            _coconut_match_check_7 = True  #358 (line in Coconut source)
            if _coconut_match_check_7:  #358 (line in Coconut source)
                a = _coconut_match_set_name_a  #358 (line in Coconut source)

                return a  #358 (line in Coconut source)

        if not _coconut_match_check_7:  #359 (line in Coconut source)
            if TYPE_CHECKING:  #359 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #359 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #359 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #359 (line in Coconut source)
                x = _coconut_sentinel  #359 (line in Coconut source)
                d = _coconut_sentinel  #359 (line in Coconut source)
            if _coconut_match_args_len == 2:  #359 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #359 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #359 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_35, _Constant)) and (_coconut.isinstance(_coconut_match_temp_36, _Changing)):  #359 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is _Constant and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, _Constant, '_Constant', 1)  #359 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _Changing and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, _Changing, '_Changing', 1)  #359 (line in Coconut source)
                    if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_38 is not None):  #359 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37[0]  #359 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_38[0]  #359 (line in Coconut source)
                        if not _coconut_match_kwargs:  #359 (line in Coconut source)
                            _coconut_match_check_7 = True  #359 (line in Coconut source)
            if _coconut_match_check_7:  #359 (line in Coconut source)
                x = _coconut_match_set_name_x  #359 (line in Coconut source)
                d = _coconut_match_set_name_d  #359 (line in Coconut source)

                return _Changing(d.__fmap__(const(x)))  #359 (line in Coconut source)

        if not _coconut_match_check_7:  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #360 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #360 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #360 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #360 (line in Coconut source)
                a = _coconut_sentinel  #360 (line in Coconut source)
                d = _coconut_sentinel  #360 (line in Coconut source)
                b = _coconut_sentinel  #360 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #360 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, _Changing):  #360 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_39  #360 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is _Changing and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, _Changing, '_Changing', 1)  #360 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_40  #360 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #360 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_41[0]  #360 (line in Coconut source)
                        if not _coconut_match_kwargs:  #360 (line in Coconut source)
                            _coconut_match_check_7 = True  #360 (line in Coconut source)
            if _coconut_match_check_7:  #360 (line in Coconut source)
                a = _coconut_match_set_name_a  #360 (line in Coconut source)
                d = _coconut_match_set_name_d  #360 (line in Coconut source)
                b = _coconut_match_set_name_b  #360 (line in Coconut source)

                later = (after)(b, a)  #361 (line in Coconut source)
                era = d.era if (isinstance)(later, _Constant) else (_coconut_op_U3c_U3e)(d.era, later.value.era)  #362 (line in Coconut source)
                return _Changing(Dynamic(era, lambda t: runActive(a if t <= d.era.end else later, t)))  #363 (line in Coconut source)



        if _coconut_match_check_7 is False:  #356 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _then:', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)




@_coconut_tco  #366 (line in Coconut source)
def _coconut_op_U7c_U3e_U3e(a: Active[T.Any], b: Active[T.Any]) -> Active[T.Any]:  #366 (line in Coconut source)
    """
    (|>>) :: Active a -> Active a -> Active a
    -- one until its end, and then the other
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(_then)(a, b)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U3e_U3e)  #366 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #374 (line in Coconut source)

def movie(xs: _coconut.typing.Iterable[Active[_coconut_typevar_A_24]]) -> Active[_coconut_typevar_A_24]:  #374 (line in Coconut source)
    """
    movie :: [Active a] -> Active a
    -- one after the other
    """  #378 (line in Coconut source)
    return reduce(_then, xs)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(movie)  #374 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #382 (line in Coconut source)
def discrete(xs: _coconut.typing.Iterable[_coconut_typevar_A_25]) -> Active[_coconut_typevar_A_25]:  #382 (line in Coconut source)
    """
    discrete :: [a] -> Active a
    -- each of the values for just as long, from 0 to 1
    """  #386 (line in Coconut source)
    values = tuple(xs)  #387 (line in Coconut source)
    assert values, "Data.Active.discrete must be called with a non-empty list."  #388 (line in Coconut source)
    return _coconut_tail_call_of(ui.__fmap__)(lambda t: values[max(0, min(len(values) - 1, int(t * len(values))))])  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discrete)  #382 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #392 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def simulate(rate: float, a: Active[_coconut_typevar_A_26]) -> T.List[_coconut_typevar_A_26]:  #392 (line in Coconut source)
    """
    simulate :: Rational -> Active a -> [a]
    -- its values during its era, with rate of them for each unit of time (or
    --  only one if it's always the same)
    """  #397 (line in Coconut source)

    def values(d: Dynamic[_coconut_typevar_A_26]) -> T.List[_coconut_typevar_A_26]:  #399 (line in Coconut source)
        step = 1 / Fraction(rate)  #400 (line in Coconut source)
        first = Fraction(d.era.start)  #401 (line in Coconut source)
        frames = int((Fraction(d.era.end) - first) / step + Fraction(1, 2))  #402 (line in Coconut source)
        times = (first + i * step for i in range(frames + 1))  #403 (line in Coconut source)
        return [d.runDynamic(int(t) if t.denominator == 1 else float(t)) for t in times]  #404 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(values, None, lambda: {"Dynamic": lambda: Dynamic, "_coconut_typevar_A_26": lambda: _coconut_typevar_A_26, "T": lambda: T})  #399 (line in Coconut source)


    if rate:  #406 (line in Coconut source)
        return _coconut_tail_call_of(onActive)(lambda x: [x,], values, a)  #406 (line in Coconut source)
    return []  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulate)  #392 (line in Coconut source)


__all__ = [  #409 (line in Coconut source)
    "Time",  #410 (line in Coconut source)
    "toTime",  #411 (line in Coconut source)
    "fromTime",  #412 (line in Coconut source)
    "Duration",  #413 (line in Coconut source)
    "toDuration",  #414 (line in Coconut source)
    "fromDuration",  #415 (line in Coconut source)
    "Era",  #416 (line in Coconut source)
    "mkEra",  #417 (line in Coconut source)
    "start",  #418 (line in Coconut source)
    "end",  #419 (line in Coconut source)
    "duration",  #420 (line in Coconut source)
    "Dynamic",  #421 (line in Coconut source)
    "mkDynamic",  #422 (line in Coconut source)
    "onDynamic",  #423 (line in Coconut source)
    "shiftDynamic",  #424 (line in Coconut source)
    "Active",  #425 (line in Coconut source)
    "mkActive",  #426 (line in Coconut source)
    "fromDynamic",  #427 (line in Coconut source)
    "isConstant",  #428 (line in Coconut source)
    "isDynamic",  #429 (line in Coconut source)
    "onActive",  #430 (line in Coconut source)
    "modActive",  #431 (line in Coconut source)
    "runActive",  #432 (line in Coconut source)
    "activeEra",  #433 (line in Coconut source)
    "setEra",  #434 (line in Coconut source)
    "atTime",  #435 (line in Coconut source)
    "activeStart",  #436 (line in Coconut source)
    "activeEnd",  #437 (line in Coconut source)
    "ui",  #438 (line in Coconut source)
    "interval",  #439 (line in Coconut source)
    "stretch",  #440 (line in Coconut source)
    "stretchTo",  #441 (line in Coconut source)
    "during",  #442 (line in Coconut source)
    "shift",  #443 (line in Coconut source)
    "backwards",  #444 (line in Coconut source)
    "snapshot",  #445 (line in Coconut source)
    "clamp",  #446 (line in Coconut source)
    "clampBefore",  #447 (line in Coconut source)
    "clampAfter",  #448 (line in Coconut source)
    "trim",  #449 (line in Coconut source)
    "trimBefore",  #450 (line in Coconut source)
    "trimAfter",  #451 (line in Coconut source)
    "after", "_coconut_op_U2d_U3e_U3e", "_coconut_op_U7c_U3e_U3e",  #452 (line in Coconut source)
    "movie",  #455 (line in Coconut source)
    "discrete",  #456 (line in Coconut source)
    "simulate"]  #457 (line in Coconut source)
