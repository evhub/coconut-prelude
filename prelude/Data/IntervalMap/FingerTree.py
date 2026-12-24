#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5ae7e67e

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.base.deriving import deriving  #18 (line in Coconut source)
from prelude.base.deriving import Ord  #18 (line in Coconut source)
from prelude.base.deriving import Read  #18 (line in Coconut source)
from prelude.base.show import showParen  #19 (line in Coconut source)
from prelude.base.show import showsPrec  #19 (line in Coconut source)
from prelude.base.show import showString  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
import prelude.Data.FingerTree as F  #21 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_Interval(_coconut.typing.Tuple['_coconut_typevar_V_0', '_coconut_typevar_V_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0]):  #25 (line in Coconut source)
        __match_args__ = ('low', 'high')  #25 (line in Coconut source)
        def __new__(cls, low: '_coconut_typevar_V_0', high: '_coconut_typevar_V_0'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def low(self) -> '_coconut_typevar_V_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def high(self) -> '_coconut_typevar_V_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_Interval(_coconut.typing.NamedTuple("Interval", [("low", '_coconut_typevar_V_0'), ("high", '_coconut_typevar_V_0')]), _coconut.typing.Generic[_coconut_typevar_V_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
@deriving(Ord, Read)  #24 (line in Coconut source)
class Interval(_coconut_data_fields_Interval[_coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_V_0]):  #25 (line in Coconut source)
    """
    data Interval v = Interval v v
    -- from low up to high, including both
    """  #29 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('low', 'high')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        low: _coconut_typevar_V_0  #25 (line in Coconut source)
        high: _coconut_typevar_V_0  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #25 (line in Coconut source)

low = ((lambda _coconut_obj: _coconut_obj.low) if TYPE_CHECKING else _coconut.operator.attrgetter("low"))  #32 (line in Coconut source)
high = ((lambda _coconut_obj: _coconut_obj.high) if TYPE_CHECKING else _coconut.operator.attrgetter("high"))  #33 (line in Coconut source)


_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #36 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def point(x: _coconut_typevar_V_1) -> Interval[_coconut_typevar_V_1]:  #36 (line in Coconut source)
    """
    point :: v -> Interval v
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(Interval)(x, x)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(point)  #36 (line in Coconut source)


class _coconut_union__Span(_coconut.union_base):  #43 (line in Coconut source)
    """The last interval, which has the greatest lower bound, and the greatest upper bound."""  #44 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    if TYPE_CHECKING:  #43 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_NoSpan], _coconut.typing.Type[_Span_]], ...]]'  #43 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Span]]'  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        _coconut_union_variants = ('_NoSpan', '_Span_')  #43 (line in Coconut source)

    @staticmethod  #48 (line in Coconut source)
    def __mempty__() -> _Span:  #49 (line in Coconut source)
        return _NoSpan()  #49 (line in Coconut source)


    if TYPE_CHECKING:  #51 (line in Coconut source)
        def __mappend__(self: _Span, other: _Span) -> _Span:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #51 (line in Coconut source)
                if _coconut.isinstance(other, _NoSpan):  #51 (line in Coconut source)
                    pass  #51 (line in Coconut source)
                elif _coconut.isinstance(other, _Span_):  #51 (line in Coconut source)
                    _coconut.match_unhandled(other)  #51 (line in Coconut source)
                    if _coconut.isinstance(self, _NoSpan) or _coconut.isinstance(self, _Span_):  #51 (line in Coconut source)
                        pass  #51 (line in Coconut source)
                    else:  #51 (line in Coconut source)
                        _coconut.match_must_be_total(self)  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut.match_unhandled(other)  #51 (line in Coconut source)
                    if _coconut.isinstance(self, _NoSpan):  #51 (line in Coconut source)
                        pass  #51 (line in Coconut source)
                    else:  #51 (line in Coconut source)
                        _coconut.match_must_be_total(self)  #51 (line in Coconut source)
            if _coconut.isinstance(other, _NoSpan):  #53 (line in Coconut source)
                return self  #53 (line in Coconut source)
            if _coconut.isinstance(self, _NoSpan):  #54 (line in Coconut source)
                return other  #54 (line in Coconut source)
            if _coconut.isinstance(self, _Span_) and _coconut.isinstance(other, _Span_):  #55 (line in Coconut source)
                high1 = self.highest  #55 (line in Coconut source)
                last = other.last  #55 (line in Coconut source)
                high2 = other.highest  #55 (line in Coconut source)
                return _Span_(last, high2 if high1 <= high2 else high1)  #55 (line in Coconut source)


            raise _coconut.NotImplementedError  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": '_Span', "return": '_Span'}, classdict=_coconut.locals())  #51 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
            if not _coconut_match_check_0:  #53 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #53 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, _NoSpan):  #53 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _NoSpan and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, _NoSpan, '_NoSpan', 0)  #53 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    self = _coconut_match_set_name_self  #53 (line in Coconut source)

                    return self  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, _NoSpan):  #54 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _NoSpan and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, _NoSpan, '_NoSpan', 0)  #54 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_3  #54 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    other = _coconut_match_set_name_other  #54 (line in Coconut source)

                    return other  #54 (line in Coconut source)

            if not _coconut_match_check_0:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #55 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #55 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_5, _Span_)) and (_coconut.isinstance(_coconut_match_temp_6, _Span_)):  #55 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Span_ and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _Span_, '_Span_', 2)  #55 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Span_ and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, _Span_, '_Span_', 2)  #55 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #55 (line in Coconut source)
                            _coconut_match_set_name_high1 = _coconut_match_temp_7[1]  #55 (line in Coconut source)
                            _coconut_match_set_name_last = _coconut_match_temp_8[0]  #55 (line in Coconut source)
                            _coconut_match_set_name_high2 = _coconut_match_temp_8[1]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    high1 = _coconut_match_set_name_high1  #55 (line in Coconut source)
                    last = _coconut_match_set_name_last  #55 (line in Coconut source)
                    high2 = _coconut_match_set_name_high2  #55 (line in Coconut source)

                    return _Span_(last, high2 if high1 <= high2 else high1)  #55 (line in Coconut source)



            if _coconut_match_check_0 is False:  #51 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Span'))(_coconut_union__Span)  #43 (line in Coconut source)
class _NoSpan(_coconut_union__Span, _coconut.collections.namedtuple("_NoSpan", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class _Span_(_coconut_union__Span, _coconut.typing.NamedTuple("_Span_", [("last", 'Interval'), ("highest", 'T.Any')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('last', 'highest')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        last: Interval  #46 (line in Coconut source)
        highest: T.Any  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (last, highest,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('last', 'highest'))  #46 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    _Span = _NoSpan | _Span_  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _coconut_union__Span.__union_variants__ = (_NoSpan, _Span_)  #43 (line in Coconut source)
    _coconut_union__Span.__union__ = _coconut_union__Span  #43 (line in Coconut source)
    _Span = _coconut_union__Span  #43 (line in Coconut source)

class _Entry(_coconut.typing.NamedTuple("_Entry", [("key", 'Interval'), ("value", 'T.Any')])):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('key', 'value')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        key: Interval  #58 (line in Coconut source)
        value: T.Any  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

    def __measure__(self) -> _Span:  #59 (line in Coconut source)
        return _Span_(self.key, self.key.high)  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #59 (line in Coconut source)

_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #98 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    class _coconut_data_fields_IntervalMap(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_2, _coconut_typevar_A_0]):  #63 (line in Coconut source)
        __match_args__ = ('entries',)  #63 (line in Coconut source)
        def __new__(cls, entries: 'T.Any') -> 'IntervalMap[_coconut.typing.Any, _coconut.typing.Any]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def entries(self) -> 'T.Any':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    class _coconut_data_fields_IntervalMap(_coconut.typing.NamedTuple("IntervalMap", [("entries", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_2, _coconut_typevar_A_0]):  #63 (line in Coconut source)
        __slots__ = ()  #63 (line in Coconut source)
@derive_data_methods  #62 (line in Coconut source)
class IntervalMap(_coconut_data_fields_IntervalMap[_coconut_typevar_V_2, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_V_2, _coconut_typevar_A_0]):  #63 (line in Coconut source)
    """
    data IntervalMap v a
    -- iterating gives the values, in the order of their intervals
    """  #67 (line in Coconut source)

    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('entries',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        entries: T.Any  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #69 (line in Coconut source)
        return (entry.value for entry in self.entries)  #69 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #71 (line in Coconut source)
        return [*self,]  #71 (line in Coconut source)


    def __len__(self) -> int:  #73 (line in Coconut source)
        return len(self.entries)  #73 (line in Coconut source)


    def __bool__(self) -> bool:  #75 (line in Coconut source)
        return bool(self.entries)  #75 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #77 (line in Coconut source)
        return [*self,][i]  #77 (line in Coconut source)


    def __contains__(self, x: T.Any) -> bool:  #79 (line in Coconut source)
        return x in [*self,]  #79 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #81 (line in Coconut source)
        return (isinstance)(other, IntervalMap) and self.entries == other.entries  #81 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #83 (line in Coconut source)
        return toList(self) < toList(other)  #83 (line in Coconut source)


    def __hash__(self) -> int:  #85 (line in Coconut source)
        return hash(self.entries)  #85 (line in Coconut source)


    def __repr__(self) -> str:  #87 (line in Coconut source)
        return f"fromList({toList(self)!r})"  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #89 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #89 (line in Coconut source)
            d > 10, _coconut_base_compose(showsPrec(11, toList(self)), (showString("fromList "), 0, False)))  #90 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    def __mempty__() -> IntervalMap[T.Any, T.Any]:  #94 (line in Coconut source)
        return empty  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __mappend__(self, other: IntervalMap[_coconut_typevar_V_2, _coconut_typevar_B_0]) -> IntervalMap[_coconut_typevar_V_2, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(union_)(self, other)  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> IntervalMap[_coconut_typevar_V_2, _coconut_typevar_B_1]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(IntervalMap)(F.unsafeFmap(lambda entry: _Entry(entry.key, func(entry.value)), self.entries))  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #101 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(IntervalMap, F.unsafeTraverse(lambda entry: fmap(_coconut_partial(_Entry, entry.key), func(entry.value)), self.entries))  #102 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries',))  #102 (line in Coconut source)

_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #105 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #105 (line in Coconut source)

def toList(m: IntervalMap[_coconut_typevar_V_3, _coconut_typevar_A_1]) -> T.List[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_3], _coconut_typevar_A_1])]:  #105 (line in Coconut source)
    """
    toList(m) is the list of m's intervals and values, in order (which isn't
    in the Haskell package, but its Show instance needs it)
    """  #109 (line in Coconut source)
    return [(entry.key, entry.value) for entry in m.entries]  #110 (line in Coconut source)


#: empty :: Ord v => IntervalMap v a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #105 (line in Coconut source)


empty: IntervalMap[T.Any, T.Any] = IntervalMap(F.empty)  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def singleton(i: Interval[_coconut_typevar_V_4], x: _coconut_typevar_A_2) -> IntervalMap[_coconut_typevar_V_4, _coconut_typevar_A_2]:  #117 (line in Coconut source)
    """
    singleton :: Ord v => Interval v -> a -> IntervalMap v a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(IntervalMap)(F.singleton(_Entry(i, x)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #117 (line in Coconut source)


_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", bound='Ord', infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def insert(i: Interval[_coconut_typevar_V_5], x: _coconut_typevar_B_2, m: IntervalMap[_coconut_typevar_V_5, _coconut_typevar_A_3]) -> IntervalMap[_coconut_typevar_V_5, _coconut.typing.Union[_coconut_typevar_A_3, _coconut_typevar_B_2]]:  #124 (line in Coconut source)
    """
    insert :: Ord v => Interval v -> a -> IntervalMap v a -> IntervalMap v a
    -- x comes before any values that are there for the same interval; an
    --  interval that ends before it starts isn't added
    """  #129 (line in Coconut source)
    if i.low > i.high:  #130 (line in Coconut source)
        return m  #131 (line in Coconut source)
    before, after = F.split(lambda span: span.last >= i, m.entries)  #132 (line in Coconut source)
    return _coconut_tail_call_of(IntervalMap)(F.append(before, F.cons(_Entry(i, x), after)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #124 (line in Coconut source)


_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", bound='Ord', infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_6], _coconut_typevar_A_4])]) -> IntervalMap[_coconut_typevar_V_6, _coconut_typevar_A_4]:  #136 (line in Coconut source)
    """
    fromList(items) is a map with each of items, a list of intervals and
    values (which isn't in the Haskell package either)
    """  #140 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(i.low <= i.high) for [i, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #141 (line in Coconut source)
    else:  #141 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #141 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
            _coconut_match_check_1 = False  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #141 (line in Coconut source)
                i = _coconut_sentinel  #141 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #141 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #141 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_9[0]  #141 (line in Coconut source)
                    if not _coconut_match_kwargs:  #141 (line in Coconut source)
                        _coconut_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                i = _coconut_match_set_name_i  #141 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #141 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'items |> filter$(def ((i, _)) => i.low <= i.high) |> sorted$(key=.[0]) |> starmap$(_Entry) |> F.fromList |> IntervalMap\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
            if _coconut_match_check_1 is False:  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('items |> filter$(def ((i, _)) => i.low <= i.high) |> sorted$(key=.[0]) |> starmap$(_Entry) |> F.fromList |> IntervalMap', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
            return i.low <= i.high  #141 (line in Coconut source)

    return _coconut_tail_call_of((IntervalMap))((F.fromList)((starmap)(_Entry, (sorted)((filter)(((lambda _coconut_lambda_arg_0: ([(i.low <= i.high) for [i, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), items), key=_coconut.operator.itemgetter((0))))))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #136 (line in Coconut source)


_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def union_(a: IntervalMap[_coconut_typevar_V_7, _coconut_typevar_A_5], b: IntervalMap[_coconut_typevar_V_7, _coconut_typevar_B_3]) -> IntervalMap[_coconut_typevar_V_7, _coconut.typing.Union[_coconut_typevar_A_5, _coconut_typevar_B_3]]:  #144 (line in Coconut source)
    """
    union :: Ord v => IntervalMap v a -> IntervalMap v a -> IntervalMap v a
    -- (union is a keyword in Coconut); a's values come first when they have
    --  the same interval
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(IntervalMap)(_merge(F.empty, a.entries, b.entries, True))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #144 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def _merge(done: F.FingerTree, first: F.FingerTree, second: F.FingerTree, favor_first: bool) -> F.FingerTree:  #153 (line in Coconut source)
        """Adds two sorted trees to done, a run from one of them at a time; whether first's entries go first if they're equal."""  #153 (line in Coconut source)

        _coconut_case_match_to_0 = F.viewl(first)  #154 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #158 (line in Coconut source)
        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #158 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, F.EmptyL):  #158 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, F.EmptyL, 'F.EmptyL', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #158 (line in Coconut source)
                _coconut_case_match_check_0 = True  #158 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
            return F.append(done, second)  #159 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_sentinel  #160 (line in Coconut source)
                entry = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, F.ConsL):  #160 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, F.ConsL, 'F.ConsL', 2)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #160 (line in Coconut source)
                    _coconut_match_set_name_entry = _coconut_match_temp_11[0]  #160 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_case_match_check_0:  #160 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #160 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
                before, after = F.split(  #161 (line in Coconut source)
                    lambda span: span.last >= entry.key if favor_first else span.last > entry.key, second)  #162 (line in Coconut source)
                return _merge(F.append(done, before), after, first, not favor_first)  #164 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(F.EmptyL, 0)[0] or F.EmptyL) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(F.ConsL, 2)[0] or F.ConsL):  #157 (line in Coconut source)
                    _coconut.match_already_handled()  #157 (line in Coconut source)
                else:  #157 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #157 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #157 (line in Coconut source)

        return None  #156 (line in Coconut source)
else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('0 done, first, second, favor_first', {"done": 'F.FingerTree', "first": 'F.FingerTree', "second": 'F.FingerTree', "favor_first": 'bool', "return": 'F.FingerTree'})  #154 (line in Coconut source)
    def _merge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
        """Adds two sorted trees to done, a run from one of them at a time; whether first's entries go first if they're equal."""  #153 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        if not _coconut_match_check_2:  #156 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("first" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("second" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("favor_first" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #156 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("first")  #156 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("second")  #156 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("favor_first")  #156 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_12  #156 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_13  #156 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_match_temp_14  #156 (line in Coconut source)
                _coconut_match_set_name_favor_first = _coconut_match_temp_15  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                done = _coconut_match_set_name_done  #156 (line in Coconut source)
                first = _coconut_match_set_name_first  #156 (line in Coconut source)
                second = _coconut_match_set_name_second  #156 (line in Coconut source)
                favor_first = _coconut_match_set_name_favor_first  #156 (line in Coconut source)

                _coconut_case_match_to_0 = F.viewl(first)  #157 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #158 (line in Coconut source)
                if TYPE_CHECKING:  #158 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, F.EmptyL):  #158 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, F.EmptyL, 'F.EmptyL', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #158 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #158 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
                    return _coconut_tail_call_of(F.append)(done, second)  #159 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
                    if TYPE_CHECKING:  #160 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_sentinel  #160 (line in Coconut source)
                        entry = _coconut_sentinel  #160 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, F.ConsL):  #160 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, F.ConsL, 'F.ConsL', 2)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #160 (line in Coconut source)
                            _coconut_match_set_name_entry = _coconut_match_temp_11[0]  #160 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #160 (line in Coconut source)
                    if _coconut_case_match_check_0:  #160 (line in Coconut source)
                        entry = _coconut_match_set_name_entry  #160 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
                        before, after = F.split(  #161 (line in Coconut source)
                            lambda span: span.last >= entry.key if favor_first else span.last > entry.key, second)  #162 (line in Coconut source)
                        return _coconut_tail_call_of(_merge)(F.append(done, before), after, first, not favor_first)  #164 (line in Coconut source)


                if _coconut_case_match_check_0 is False:  #157 (line in Coconut source)
                    if TYPE_CHECKING:  #157 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #157 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(F.EmptyL, 0)[0] or F.EmptyL) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(F.ConsL, 2)[0] or F.ConsL):  #157 (line in Coconut source)
                            _coconut.match_already_handled()  #157 (line in Coconut source)
                        else:  #157 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_0)  #157 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_0)  #157 (line in Coconut source)


        if _coconut_match_check_2 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merge:', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #167 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def intersections(i: Interval[_coconut_typevar_V_8], m: IntervalMap[_coconut_typevar_V_8, _coconut_typevar_A_6]) -> T.List[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_8], _coconut_typevar_A_6])]:  #167 (line in Coconut source)
    """
    intersections :: Ord v => Interval v -> IntervalMap v a -> [(Interval v, a)]
    -- every interval that has a point in common with i
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(_in_range)(i.low, i.high, m)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersections)  #167 (line in Coconut source)


_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #175 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def dominators(i: Interval[_coconut_typevar_V_9], m: IntervalMap[_coconut_typevar_V_9, _coconut_typevar_A_7]) -> T.List[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_9], _coconut_typevar_A_7])]:  #175 (line in Coconut source)
    """
    dominators :: Ord v => Interval v -> IntervalMap v a -> [(Interval v, a)]
    -- every interval that contains all of i
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(_in_range)(i.high, i.low, m)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dominators)  #175 (line in Coconut source)


_coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def search(x: _coconut_typevar_V_10, m: IntervalMap[_coconut_typevar_V_10, _coconut_typevar_A_8]) -> T.List[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_10], _coconut_typevar_A_8])]:  #183 (line in Coconut source)
    """
    search :: Ord v => v -> IntervalMap v a -> [(Interval v, a)]
    -- every interval that contains x
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(_in_range)(x, x, m)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(search)  #183 (line in Coconut source)


def _starts_after(x: T.Any) -> _coconut.typing.Callable[[_Span], bool]:  #191 (line in Coconut source)
    def _coconut_lambda_1(span: T.Any):  #191 (line in Coconut source)
        return span.last.low > x  #191 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"T": lambda: T})  #191 (line in Coconut source)



    return _coconut_lambda_1  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starts_after)  #191 (line in Coconut source)


def _in_range(lo: T.Any, hi: T.Any, m: IntervalMap[T.Any, T.Any]) -> T.List[T.Any]:  #194 (line in Coconut source)
    """The intervals that start by hi and end no earlier than lo."""  #195 (line in Coconut source)
    def _coconut_where_next_match_0(entries: F.FingerTree):  #197 (line in Coconut source)
        _coconut_case_match_to_1 = F.viewl(F.dropUntil(lambda span: lo <= span.highest, entries))  #198 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_sentinel  #199 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #199 (line in Coconut source)
            entry = _coconut_sentinel  #199 (line in Coconut source)
            rest = _coconut_sentinel  #199 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, F.ConsL):  #199 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_1, F.ConsL, 'F.ConsL', 2)  # type: _coconut_matched_fields  #199 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #199 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_temp_16[0]  #199 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #199 (line in Coconut source)
                _coconut_case_match_check_1 = True  #199 (line in Coconut source)
        if _coconut_case_match_check_1:  #199 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #199 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #199 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #199 (line in Coconut source)
            return ((entry.key, entry.value), rest)  #199 (line in Coconut source)
        return None  #200 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_next_match_0, None, lambda: {"F": lambda: F})  #197 (line in Coconut source)


    return [*unfold(_coconut_where_next_match_0, F.takeUntil(_starts_after(hi), m.entries)),]  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_range)  #194 (line in Coconut source)


_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def bounds(m: IntervalMap[_coconut_typevar_V_11, T.Any]) -> Maybe[Interval[_coconut_typevar_V_11]]:  #203 (line in Coconut source)
    """
    bounds :: Ord v => IntervalMap v a -> Maybe (Interval v)
    -- the smallest interval that contains all of m's
    """  #207 (line in Coconut source)
    _coconut_case_match_to_2 = F.viewl(m.entries)  #208 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #209 (line in Coconut source)
    if TYPE_CHECKING:  #209 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #209 (line in Coconut source)
        entry = _coconut_sentinel  #209 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, F.ConsL):  #209 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_2, F.ConsL, 'F.ConsL', 2)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #209 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_17[0]  #209 (line in Coconut source)
            _coconut_case_match_check_2 = True  #209 (line in Coconut source)
    if _coconut_case_match_check_2:  #209 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #209 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #209 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Interval(entry.key.low, F.measure(m.entries).highest))  #209 (line in Coconut source)
    return nothing  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounds)  #203 (line in Coconut source)


_coconut_typevar_V_12 = _coconut.typing.TypeVar("_coconut_typevar_V_12", infer_variance=True)  #213 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def leastView(m: IntervalMap[_coconut_typevar_V_12, _coconut_typevar_A_9]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[Interval[_coconut_typevar_V_12], _coconut_typevar_A_9]), IntervalMap[_coconut_typevar_V_12, _coconut_typevar_A_9]])]:  #213 (line in Coconut source)
    """
    leastView :: Ord v => IntervalMap v a -> Maybe ((Interval v, a), IntervalMap v a)
    -- the first interval and its value, and the rest of the map
    """  #217 (line in Coconut source)
    _coconut_case_match_to_3 = F.viewl(m.entries)  #218 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #219 (line in Coconut source)
    if TYPE_CHECKING:  #219 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #219 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #219 (line in Coconut source)
        entry = _coconut_sentinel  #219 (line in Coconut source)
        rest = _coconut_sentinel  #219 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, F.ConsL):  #219 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, F.ConsL, 'F.ConsL', 2)  # type: _coconut_matched_fields  #219 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #219 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_18[0]  #219 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_18[1]  #219 (line in Coconut source)
            _coconut_case_match_check_3 = True  #219 (line in Coconut source)
    if _coconut_case_match_check_3:  #219 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #219 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #219 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #219 (line in Coconut source)
        return _coconut_tail_call_of(Just)(((entry.key, entry.value), IntervalMap(rest)))  #219 (line in Coconut source)
    return nothing  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leastView)  #213 (line in Coconut source)


_coconut_typevar_V_13 = _coconut.typing.TypeVar("_coconut_typevar_V_13", infer_variance=True)  #223 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #223 (line in Coconut source)

def splitAfter(x: _coconut_typevar_V_13, m: IntervalMap[_coconut_typevar_V_13, _coconut_typevar_A_10]) -> (_coconut.typing.Tuple[IntervalMap[_coconut_typevar_V_13, _coconut_typevar_A_10], IntervalMap[_coconut_typevar_V_13, _coconut_typevar_A_10]]):  #223 (line in Coconut source)
    """
    splitAfter :: Ord v => v -> IntervalMap v a -> (IntervalMap v a, IntervalMap v a)
    -- the intervals that start by x, and those that start after it
    """  #227 (line in Coconut source)
    _coconut_where_before_0, _coconut_where_after_0 = F.split(_starts_after(x), m.entries)  #229 (line in Coconut source)


    return IntervalMap(_coconut_where_before_0), IntervalMap(_coconut_where_after_0)  #228 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAfter)  #223 (line in Coconut source)


__all__ = [  #232 (line in Coconut source)
    "Interval",  #233 (line in Coconut source)
    "low",  #234 (line in Coconut source)
    "high",  #235 (line in Coconut source)
    "point",  #236 (line in Coconut source)
    "IntervalMap",  #237 (line in Coconut source)
    "toList",  #238 (line in Coconut source)
    "empty",  #239 (line in Coconut source)
    "singleton",  #240 (line in Coconut source)
    "insert",  #241 (line in Coconut source)
    "fromList",  #242 (line in Coconut source)
    "union_",  #243 (line in Coconut source)
    "intersections",  #244 (line in Coconut source)
    "dominators",  #245 (line in Coconut source)
    "search",  #246 (line in Coconut source)
    "bounds",  #247 (line in Coconut source)
    "leastView",  #248 (line in Coconut source)
    "splitAfter"]  #249 (line in Coconut source)
