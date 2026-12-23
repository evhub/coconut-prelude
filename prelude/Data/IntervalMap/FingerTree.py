#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f9c6c09

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Data/IntervalMap/FingerTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.IntervalMap.FingerTree (the fingertree package): maps from closed
intervals, for finding every interval that has a point in it, or that
intersects another.

    composers = fromList([
        (Interval(1685, 1750), "Bach"), (Interval(1756, 1791), "Mozart"), (Interval(1770, 1827), "Beethoven"),
    ])
    [name for _, name in search(1780, composers)] == ["Mozart", "Beethoven"]

There can be several values for the same interval. The entries are in the
order of their intervals.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.show import showParen  #18 (line in Coconut source)
from prelude.base.show import showsPrec  #18 (line in Coconut source)
from prelude.base.show import showString  #18 (line in Coconut source)
from prelude.base.types import Ord  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
import prelude.Data.FingerTree as F  #20 (line in Coconut source)
from prelude.util import deriving  #21 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_Interval(_coconut.typing.Tuple['_coconut_typevar_V_0', '_coconut_typevar_V_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0]):  #24 (line in Coconut source)
        __match_args__ = ('low', 'high')  #24 (line in Coconut source)
        def __new__(cls, low: '_coconut_typevar_V_0', high: '_coconut_typevar_V_0'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def low(self) -> '_coconut_typevar_V_0':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def high(self) -> '_coconut_typevar_V_0':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_Interval(_coconut.typing.NamedTuple("Interval", [("low", '_coconut_typevar_V_0'), ("high", '_coconut_typevar_V_0')]), _coconut.typing.Generic[_coconut_typevar_V_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class Interval(_coconut_data_fields_Interval[_coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_V_0]):  #24 (line in Coconut source)
    """
    data Interval v = Interval v v
    -- from low up to high, including both
    """  #28 (line in Coconut source)


    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('low', 'high')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        low: _coconut_typevar_V_0  #24 (line in Coconut source)
        high: _coconut_typevar_V_0  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #24 (line in Coconut source)

deriving("Ord", "Read")(Interval)  #31 (line in Coconut source)


low = ((lambda _coconut_obj: _coconut_obj.low) if TYPE_CHECKING else _coconut.operator.attrgetter("low"))  #34 (line in Coconut source)
high = ((lambda _coconut_obj: _coconut_obj.high) if TYPE_CHECKING else _coconut.operator.attrgetter("high"))  #35 (line in Coconut source)


_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #38 (line in Coconut source)

def point(x: _coconut_typevar_V_1) -> Interval[_coconut_typevar_V_1]:  #38 (line in Coconut source)
    """
    point :: v -> Interval v
    """  #41 (line in Coconut source)
    return Interval(x, x)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(point)  #38 (line in Coconut source)


class _coconut_union__Span(_coconut.union_base):  #45 (line in Coconut source)
    """The last interval, which has the greatest lower bound, and the greatest upper bound."""  #46 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_NoSpan], _coconut.typing.Type[_Span_]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Span]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('_NoSpan', '_Span_')  #45 (line in Coconut source)

    @staticmethod  #50 (line in Coconut source)
    def __mempty__() -> _Span:  #51 (line in Coconut source)
        return _NoSpan()  #51 (line in Coconut source)


    if TYPE_CHECKING:  #53 (line in Coconut source)
        def __mappend__(self: _Span, other: _Span) -> _Span:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)

            if _coconut.isinstance(other, _NoSpan):  #55 (line in Coconut source)
                return self  #55 (line in Coconut source)
            if _coconut.isinstance(self, _NoSpan):  #56 (line in Coconut source)
                return other  #56 (line in Coconut source)
            if _coconut.isinstance(self, _Span_) and _coconut.isinstance(other, _Span_):  #57 (line in Coconut source)
                high1 = self.highest  #57 (line in Coconut source)
                last = other.last  #57 (line in Coconut source)
                high2 = other.highest  #57 (line in Coconut source)
                return _Span_(last, high2 if high1 <= high2 else high1)  #57 (line in Coconut source)


            raise _coconut.NotImplementedError  #53 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _Span, other: _Span) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            if _coconut.isinstance(other, _NoSpan):  #53 (line in Coconut source)
                pass  #53 (line in Coconut source)
            elif _coconut.isinstance(other, _Span_):  #53 (line in Coconut source)
                _coconut.match_unhandled(other)  #53 (line in Coconut source)
                if _coconut.isinstance(self, _NoSpan) or _coconut.isinstance(self, _Span_):  #53 (line in Coconut source)
                    pass  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #53 (line in Coconut source)
            else:  #53 (line in Coconut source)
                _coconut.match_unhandled(other)  #53 (line in Coconut source)
                if _coconut.isinstance(self, _NoSpan):  #53 (line in Coconut source)
                    pass  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #53 (line in Coconut source)

    else:  #53 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": '_Span', "return": '_Span'}, classdict=_coconut.locals())  #53 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #53 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #53 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #53 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
            if not _coconut_match_check_0:  #55 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #55 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #55 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, _NoSpan):  #55 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _NoSpan and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, _NoSpan, '_NoSpan', 0)  #55 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    self = _coconut_match_set_name_self  #55 (line in Coconut source)

                    return self  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #56 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, _NoSpan):  #56 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _NoSpan and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, _NoSpan, '_NoSpan', 0)  #56 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_3  #56 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    other = _coconut_match_set_name_other  #56 (line in Coconut source)

                    return other  #56 (line in Coconut source)

            if not _coconut_match_check_0:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #57 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_5, _Span_)) and (_coconut.isinstance(_coconut_match_temp_6, _Span_)):  #57 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Span_ and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _Span_, '_Span_', 2)  #57 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Span_ and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, _Span_, '_Span_', 2)  #57 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #57 (line in Coconut source)
                            _coconut_match_set_name_high1 = _coconut_match_temp_7[1]  #57 (line in Coconut source)
                            _coconut_match_set_name_last = _coconut_match_temp_8[0]  #57 (line in Coconut source)
                            _coconut_match_set_name_high2 = _coconut_match_temp_8[1]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    high1 = _coconut_match_set_name_high1  #57 (line in Coconut source)
                    last = _coconut_match_set_name_last  #57 (line in Coconut source)
                    high2 = _coconut_match_set_name_high2  #57 (line in Coconut source)

                    return _Span_(last, high2 if high1 <= high2 else high1)  #57 (line in Coconut source)



            if _coconut_match_check_0 is False:  #53 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Span'))(_coconut_union__Span)  #45 (line in Coconut source)
class _NoSpan(_coconut_union__Span, _coconut.collections.namedtuple("_NoSpan", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class _Span_(_coconut_union__Span, _coconut.typing.NamedTuple("_Span_", [("last", 'Interval'), ("highest", 'T.Any')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('last', 'highest')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        last: Interval  #48 (line in Coconut source)
        highest: T.Any  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (last, highest,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('last', 'highest'))  #48 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    _Span = _NoSpan | _Span_  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union__Span.__union_variants__ = (_NoSpan, _Span_)  #45 (line in Coconut source)
    _coconut_union__Span.__union__ = _coconut_union__Span  #45 (line in Coconut source)
    _Span = _coconut_union__Span  #45 (line in Coconut source)

class _Entry(_coconut.typing.NamedTuple("_Entry", [("key", 'Interval'), ("value", 'T.Any')])):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('key', 'value')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        key: Interval  #60 (line in Coconut source)
        value: T.Any  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    def __measure__(self) -> _Span:  #61 (line in Coconut source)
        return _Span_(self.key, self.key.high)  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #61 (line in Coconut source)

_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #100 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    class _coconut_data_fields_IntervalMap(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_2, _coconut_typevar_A_0]):  #65 (line in Coconut source)
        __match_args__ = ('entries',)  #65 (line in Coconut source)
        def __new__(cls, entries: 'T.Any') -> 'IntervalMap[_coconut.typing.Any, _coconut.typing.Any]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def entries(self) -> 'T.Any':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    class _coconut_data_fields_IntervalMap(_coconut.typing.NamedTuple("IntervalMap", [("entries", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_2, _coconut_typevar_A_0]):  #65 (line in Coconut source)
        __slots__ = ()  #65 (line in Coconut source)
@derive_data_methods  #64 (line in Coconut source)
class IntervalMap(_coconut_data_fields_IntervalMap[_coconut_typevar_V_2, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_V_2, _coconut_typevar_A_0]):  #65 (line in Coconut source)
    """
    data IntervalMap v a
    -- iterating gives the values, in the order of their intervals
    """  #69 (line in Coconut source)

    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('entries',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        entries: T.Any  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #71 (line in Coconut source)
        return (entry.value for entry in self.entries)  #71 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #73 (line in Coconut source)
        return [*self,]  #73 (line in Coconut source)


    def __len__(self) -> int:  #75 (line in Coconut source)
        return len(self.entries)  #75 (line in Coconut source)


    def __bool__(self) -> bool:  #77 (line in Coconut source)
        return bool(self.entries)  #77 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #79 (line in Coconut source)
        return [*self,][i]  #79 (line in Coconut source)


    def __contains__(self, x: T.Any) -> bool:  #81 (line in Coconut source)
        return x in [*self,]  #81 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #83 (line in Coconut source)
        return (isinstance)(other, IntervalMap) and self.entries == other.entries  #83 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #85 (line in Coconut source)
        return toList(self) < toList(other)  #85 (line in Coconut source)


    def __hash__(self) -> int:  #87 (line in Coconut source)
        return hash(self.entries)  #87 (line in Coconut source)


    def __repr__(self) -> str:  #89 (line in Coconut source)
        return f"fromList({toList(self)!r})"  #89 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #91 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #91 (line in Coconut source)
            d > 10, _coconut_base_compose(showsPrec(11, toList(self)), (showString("fromList "), 0, False)))  #92 (line in Coconut source)


    @staticmethod  #95 (line in Coconut source)
    def __mempty__() -> IntervalMap[T.Any, T.Any]:  #96 (line in Coconut source)
        return empty  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __mappend__(self, other: IntervalMap[_coconut_typevar_V_2, _coconut_typevar_B_0]) -> IntervalMap[_coconut_typevar_V_2, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(union_)(self, other)  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> IntervalMap[_coconut_typevar_V_2, _coconut_typevar_B_1]:  #100 (line in Coconut source)
        return _coconut_tail_call_of(IntervalMap)(F.unsafeFmap(lambda entry: _Entry(entry.key, func(entry.value)), self.entries))  #101 (line in Coconut source)


    @_coconut_tco  #103 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #103 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(IntervalMap, F.unsafeTraverse(lambda entry: fmap(_coconut_partial(_Entry, entry.key), func(entry.value)), self.entries))  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries',))  #104 (line in Coconut source)

_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #107 (line in Coconut source)

def toList(m: IntervalMap[_coconut_typevar_V_3, _coconut_typevar_A_1]) -> T.List[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_3], _coconut_typevar_A_1])]:  #107 (line in Coconut source)
    """
    toList(m) is the list of m's intervals and values, in order (which isn't
    in the Haskell package, but its Show instance needs it)
    """  #111 (line in Coconut source)
    return [(entry.key, entry.value) for entry in m.entries]  #112 (line in Coconut source)


#: empty :: Ord v => IntervalMap v a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #107 (line in Coconut source)


empty: IntervalMap[T.Any, T.Any] = IntervalMap(F.empty)  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)


_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #119 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def singleton(i: Interval[_coconut_typevar_V_4], x: _coconut_typevar_A_2) -> IntervalMap[_coconut_typevar_V_4, _coconut_typevar_A_2]:  #119 (line in Coconut source)
    """
    singleton :: Ord v => Interval v -> a -> IntervalMap v a
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(IntervalMap)(F.singleton(_Entry(i, x)))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #119 (line in Coconut source)


_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", bound='Ord', infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def insert(i: Interval[_coconut_typevar_V_5], x: _coconut_typevar_B_2, m: IntervalMap[_coconut_typevar_V_5, _coconut_typevar_A_3]) -> IntervalMap[_coconut_typevar_V_5, _coconut.typing.Union[_coconut_typevar_A_3, _coconut_typevar_B_2]]:  #126 (line in Coconut source)
    """
    insert :: Ord v => Interval v -> a -> IntervalMap v a -> IntervalMap v a
    -- x comes before any values that are there for the same interval; an
    --  interval that ends before it starts isn't added
    """  #131 (line in Coconut source)
    if i.low > i.high:  #132 (line in Coconut source)
        return m  #133 (line in Coconut source)
    before, after = F.split(lambda span: span.last >= i, m.entries)  #134 (line in Coconut source)
    return _coconut_tail_call_of(IntervalMap)(F.append(before, F.cons(_Entry(i, x), after)))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #126 (line in Coconut source)


_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", bound='Ord', infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_6], _coconut_typevar_A_4])]) -> IntervalMap[_coconut_typevar_V_6, _coconut_typevar_A_4]:  #138 (line in Coconut source)
    """
    fromList(items) is a map with each of items, a list of intervals and
    values (which isn't in the Haskell package either)
    """  #142 (line in Coconut source)
    if TYPE_CHECKING:  #143 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(i.low <= i.high) for [i, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #143 (line in Coconut source)
    else:  #143 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #143 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
            _coconut_match_check_1 = False  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #143 (line in Coconut source)
                i = _coconut_sentinel  #143 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #143 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #143 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_9[0]  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                i = _coconut_match_set_name_i  #143 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #143 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'items |> filter$(def ((i, _)) => i.low <= i.high) |> sorted$(key=.[0]) |> starmap$(_Entry) |> F.fromList |> IntervalMap\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #143 (line in Coconut source)
            if _coconut_match_check_1 is False:  #143 (line in Coconut source)
                raise _coconut_FunctionMatchError('items |> filter$(def ((i, _)) => i.low <= i.high) |> sorted$(key=.[0]) |> starmap$(_Entry) |> F.fromList |> IntervalMap', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)
            return i.low <= i.high  #143 (line in Coconut source)

    return _coconut_tail_call_of((IntervalMap))((F.fromList)((starmap)(_Entry, (sorted)((filter)(((lambda _coconut_lambda_arg_0: ([(i.low <= i.high) for [i, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), items), key=_coconut.operator.itemgetter((0))))))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #138 (line in Coconut source)


_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def union_(a: IntervalMap[_coconut_typevar_V_7, _coconut_typevar_A_5], b: IntervalMap[_coconut_typevar_V_7, _coconut_typevar_B_3]) -> IntervalMap[_coconut_typevar_V_7, _coconut.typing.Union[_coconut_typevar_A_5, _coconut_typevar_B_3]]:  #146 (line in Coconut source)
    """
    union :: Ord v => IntervalMap v a -> IntervalMap v a -> IntervalMap v a
    -- (union is a keyword in Coconut); a's values come first when they have
    --  the same interval
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(IntervalMap)(_merge(F.empty, a.entries, b.entries, True))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #146 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def _merge(done: F.FingerTree, first: F.FingerTree, second: F.FingerTree, favor_first: bool) -> F.FingerTree:  #155 (line in Coconut source)
        """Adds two sorted trees to done, a run from one of them at a time; whether first's entries go first if they're equal."""  #155 (line in Coconut source)

        _coconut_case_match_to_0 = F.viewl(first)  #156 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #160 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, F.EmptyL):  #160 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, F.EmptyL, 'F.EmptyL', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #160 (line in Coconut source)
                _coconut_case_match_check_0 = True  #160 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
            return F.append(done, second)  #161 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_sentinel  #162 (line in Coconut source)
                entry = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, F.ConsL):  #162 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, F.ConsL, 'F.ConsL', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #162 (line in Coconut source)
                    _coconut_match_set_name_entry = _coconut_match_temp_11[0]  #162 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_case_match_check_0:  #162 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #162 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
                before, after = F.split(  #163 (line in Coconut source)
                    lambda span: span.last >= entry.key if favor_first else span.last > entry.key, second)  #164 (line in Coconut source)
                return _merge(F.append(done, before), after, first, not favor_first)  #166 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(F.EmptyL, 0)[0] or F.EmptyL) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(F.ConsL, 2)[0] or F.ConsL):  #159 (line in Coconut source)
                    _coconut.match_already_handled()  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #159 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #159 (line in Coconut source)

        return None  #158 (line in Coconut source)
else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('0 done, first, second, favor_first', {"done": 'F.FingerTree', "first": 'F.FingerTree', "second": 'F.FingerTree', "favor_first": 'bool', "return": 'F.FingerTree'})  #156 (line in Coconut source)
    def _merge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """Adds two sorted trees to done, a run from one of them at a time; whether first's entries go first if they're equal."""  #155 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        if not _coconut_match_check_2:  #158 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("first" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("second" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("favor_first" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #158 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("first")  #158 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("second")  #158 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("favor_first")  #158 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_12  #158 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_13  #158 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_match_temp_14  #158 (line in Coconut source)
                _coconut_match_set_name_favor_first = _coconut_match_temp_15  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                done = _coconut_match_set_name_done  #158 (line in Coconut source)
                first = _coconut_match_set_name_first  #158 (line in Coconut source)
                second = _coconut_match_set_name_second  #158 (line in Coconut source)
                favor_first = _coconut_match_set_name_favor_first  #158 (line in Coconut source)

                _coconut_case_match_to_0 = F.viewl(first)  #159 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
                if TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, F.EmptyL):  #160 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, F.EmptyL, 'F.EmptyL', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #160 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #160 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
                    return _coconut_tail_call_of(F.append)(done, second)  #161 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
                    if TYPE_CHECKING:  #162 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_sentinel  #162 (line in Coconut source)
                        entry = _coconut_sentinel  #162 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, F.ConsL):  #162 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, F.ConsL, 'F.ConsL', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #162 (line in Coconut source)
                            _coconut_match_set_name_entry = _coconut_match_temp_11[0]  #162 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #162 (line in Coconut source)
                    if _coconut_case_match_check_0:  #162 (line in Coconut source)
                        entry = _coconut_match_set_name_entry  #162 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
                        before, after = F.split(  #163 (line in Coconut source)
                            lambda span: span.last >= entry.key if favor_first else span.last > entry.key, second)  #164 (line in Coconut source)
                        return _coconut_tail_call_of(_merge)(F.append(done, before), after, first, not favor_first)  #166 (line in Coconut source)


                if _coconut_case_match_check_0 is False:  #159 (line in Coconut source)
                    if TYPE_CHECKING:  #159 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #159 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(F.EmptyL, 0)[0] or F.EmptyL) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(F.ConsL, 2)[0] or F.ConsL):  #159 (line in Coconut source)
                            _coconut.match_already_handled()  #159 (line in Coconut source)
                        else:  #159 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_0)  #159 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_0)  #159 (line in Coconut source)


        if _coconut_match_check_2 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge:', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)




_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #169 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def intersections(i: Interval[_coconut_typevar_V_8], m: IntervalMap[_coconut_typevar_V_8, _coconut_typevar_A_6]) -> T.List[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_8], _coconut_typevar_A_6])]:  #169 (line in Coconut source)
    """
    intersections :: Ord v => Interval v -> IntervalMap v a -> [(Interval v, a)]
    -- every interval that has a point in common with i
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_in_range)(i.low, i.high, m)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersections)  #169 (line in Coconut source)


_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #177 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #177 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def dominators(i: Interval[_coconut_typevar_V_9], m: IntervalMap[_coconut_typevar_V_9, _coconut_typevar_A_7]) -> T.List[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_9], _coconut_typevar_A_7])]:  #177 (line in Coconut source)
    """
    dominators :: Ord v => Interval v -> IntervalMap v a -> [(Interval v, a)]
    -- every interval that contains all of i
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(_in_range)(i.high, i.low, m)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dominators)  #177 (line in Coconut source)


_coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #185 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def search(x: _coconut_typevar_V_10, m: IntervalMap[_coconut_typevar_V_10, _coconut_typevar_A_8]) -> T.List[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_10], _coconut_typevar_A_8])]:  #185 (line in Coconut source)
    """
    search :: Ord v => v -> IntervalMap v a -> [(Interval v, a)]
    -- every interval that contains x
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(_in_range)(x, x, m)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(search)  #185 (line in Coconut source)


def _starts_after(x: T.Any) -> _coconut.typing.Callable[[_Span], bool]:  #193 (line in Coconut source)
    def _coconut_lambda_1(span: T.Any):  #193 (line in Coconut source)
        return span.last.low > x  #193 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"T": lambda: T})  #193 (line in Coconut source)



    return _coconut_lambda_1  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starts_after)  #193 (line in Coconut source)


def _in_range(lo: T.Any, hi: T.Any, m: IntervalMap[T.Any, T.Any]) -> T.List[T.Any]:  #196 (line in Coconut source)
    """The intervals that start by hi and end no earlier than lo."""  #197 (line in Coconut source)
    def _coconut_where_next_match_0(entries: F.FingerTree):  #199 (line in Coconut source)
        _coconut_case_match_to_1 = F.viewl(F.dropUntil(lambda span: lo <= span.highest, entries))  #200 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #201 (line in Coconut source)
        if TYPE_CHECKING:  #201 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_sentinel  #201 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #201 (line in Coconut source)
            entry = _coconut_sentinel  #201 (line in Coconut source)
            rest = _coconut_sentinel  #201 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, F.ConsL):  #201 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_1, F.ConsL, 'F.ConsL', 2)  # type: _coconut_matched_fields  #201 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #201 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_16[0]  #201 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #201 (line in Coconut source)
                _coconut_case_match_check_1 = True  #201 (line in Coconut source)
        if _coconut_case_match_check_1:  #201 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #201 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #201 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #201 (line in Coconut source)
            return ((entry.key, entry.value), rest)  #201 (line in Coconut source)
        return None  #202 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_next_match_0, None, lambda: {"F": lambda: F})  #199 (line in Coconut source)


    return [*unfold(_coconut_where_next_match_0, F.takeUntil(_starts_after(hi), m.entries)),]  #198 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_range)  #196 (line in Coconut source)


_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def bounds(m: IntervalMap[_coconut_typevar_V_11, T.Any]) -> Maybe[Interval[_coconut_typevar_V_11]]:  #205 (line in Coconut source)
    """
    bounds :: Ord v => IntervalMap v a -> Maybe (Interval v)
    -- the smallest interval that contains all of m's
    """  #209 (line in Coconut source)
    _coconut_case_match_to_2 = F.viewl(m.entries)  #210 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #211 (line in Coconut source)
    if TYPE_CHECKING:  #211 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #211 (line in Coconut source)
        entry = _coconut_sentinel  #211 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, F.ConsL):  #211 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_2, F.ConsL, 'F.ConsL', 2)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #211 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_17[0]  #211 (line in Coconut source)
            _coconut_case_match_check_2 = True  #211 (line in Coconut source)
    if _coconut_case_match_check_2:  #211 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #211 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #211 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Interval(entry.key.low, F.measure(m.entries).highest))  #211 (line in Coconut source)
    return nothing  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounds)  #205 (line in Coconut source)


_coconut_typevar_V_12 = _coconut.typing.TypeVar("_coconut_typevar_V_12", infer_variance=True)  #215 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #215 (line in Coconut source)
def leastView(m: IntervalMap[_coconut_typevar_V_12, _coconut_typevar_A_9]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_12], _coconut_typevar_A_9]), IntervalMap[_coconut_typevar_V_12, _coconut_typevar_A_9]])]:  #215 (line in Coconut source)
    """
    leastView :: Ord v => IntervalMap v a -> Maybe ((Interval v, a), IntervalMap v a)
    -- the first interval and its value, and the rest of the map
    """  #219 (line in Coconut source)
    _coconut_case_match_to_3 = F.viewl(m.entries)  #220 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #221 (line in Coconut source)
    if TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #221 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #221 (line in Coconut source)
        entry = _coconut_sentinel  #221 (line in Coconut source)
        rest = _coconut_sentinel  #221 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, F.ConsL):  #221 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, F.ConsL, 'F.ConsL', 2)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #221 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_18[0]  #221 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_18[1]  #221 (line in Coconut source)
            _coconut_case_match_check_3 = True  #221 (line in Coconut source)
    if _coconut_case_match_check_3:  #221 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #221 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #221 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #221 (line in Coconut source)
        return _coconut_tail_call_of(Just)(((entry.key, entry.value), IntervalMap(rest)))  #221 (line in Coconut source)
    return nothing  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leastView)  #215 (line in Coconut source)


_coconut_typevar_V_13 = _coconut.typing.TypeVar("_coconut_typevar_V_13", infer_variance=True)  #225 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #225 (line in Coconut source)

def splitAfter(x: _coconut_typevar_V_13, m: IntervalMap[_coconut_typevar_V_13, _coconut_typevar_A_10]) -> (_coconut.typing.Tuple[IntervalMap[_coconut_typevar_V_13, _coconut_typevar_A_10], IntervalMap[_coconut_typevar_V_13, _coconut_typevar_A_10]]):  #225 (line in Coconut source)
    """
    splitAfter :: Ord v => v -> IntervalMap v a -> (IntervalMap v a, IntervalMap v a)
    -- the intervals that start by x, and those that start after it
    """  #229 (line in Coconut source)
    _coconut_where_before_0, _coconut_where_after_0 = F.split(_starts_after(x), m.entries)  #231 (line in Coconut source)


    return IntervalMap(_coconut_where_before_0), IntervalMap(_coconut_where_after_0)  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAfter)  #225 (line in Coconut source)


__all__ = [  #234 (line in Coconut source)
    "Interval",  #235 (line in Coconut source)
    "low",  #236 (line in Coconut source)
    "high",  #237 (line in Coconut source)
    "point",  #238 (line in Coconut source)
    "IntervalMap",  #239 (line in Coconut source)
    "toList",  #240 (line in Coconut source)
    "empty",  #241 (line in Coconut source)
    "singleton",  #242 (line in Coconut source)
    "insert",  #243 (line in Coconut source)
    "fromList",  #244 (line in Coconut source)
    "union_",  #245 (line in Coconut source)
    "intersections",  #246 (line in Coconut source)
    "dominators",  #247 (line in Coconut source)
    "search",  #248 (line in Coconut source)
    "bounds",  #249 (line in Coconut source)
    "leastView",  #250 (line in Coconut source)
    "splitAfter"]  #251 (line in Coconut source)
