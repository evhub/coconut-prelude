#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa8a688b1

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Test/QuickCheck/Instances.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.QuickCheck.Instances: arbitrary and shrink for the types of the other
modules whose values can't be made just by filling in their fields: the
instances that QuickCheck itself has for base and containers, and those of
the quickcheck-instances package. arbitrary finds them without this being
imported, and gives

    arbitrary(UTCTime), arbitrary(Word8), arbitrary(Seq[str]), ...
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)
from fractions import Fraction as _Fraction  #12 (line in Coconut source)

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import liftA2  #14 (line in Coconut source)
from prelude.base.foldable import toList  #15 (line in Coconut source)
from prelude.base.instances import instance  #16 (line in Coconut source)
from prelude.Data.Array import Array  #17 (line in Coconut source)
from prelude.Data.Array import listArray  #17 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #18 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #18 (line in Coconut source)
from prelude.Data.DList import DList  #19 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #20 (line in Coconut source)
from prelude.Data.Int import FixedInt  #21 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #22 (line in Coconut source)
from prelude.Data.Sequence import Seq  #23 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #24 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #25 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #25 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #25 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import minutesToTimeZone  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToTime  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeToTimeOfDay  #26 (line in Coconut source)
from prelude.Data.UUID import UUID  #33 (line in Coconut source)
from prelude.Data.Version import Version  #34 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #35 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #36 (line in Coconut source)
from prelude.Test.QuickCheck import Positive  #36 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #36 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #36 (line in Coconut source)
from prelude.Test.QuickCheck import oneof  #36 (line in Coconut source)
from prelude.Test.QuickCheck import shrink  #36 (line in Coconut source)
from prelude.Test.QuickCheck import shrinkIntegral  #36 (line in Coconut source)
from prelude.Test.QuickCheck import shrinkList  #36 (line in Coconut source)
from prelude.Test.QuickCheck import shrinkMap  #36 (line in Coconut source)
from prelude.Test.QuickCheck import sized  #36 (line in Coconut source)
import prelude.Data.Bimap as _Bimap  #48 (line in Coconut source)
import prelude.Data.Heap as _Heap  #49 (line in Coconut source)
import prelude.Data.MultiSet as _MultiSet  #50 (line in Coconut source)
import prelude.Data.OrdPSQ as _OrdPSQ  #51 (line in Coconut source)


def _via(tp: T.Any, via: _coconut.typing.Callable[..., T.Any], to: _coconut.typing.Callable[[T.Any], T.Any], back: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  #54 (line in Coconut source)
    """
    Declare the instance of a type whose values to makes from those of the
    type that via gives for its arguments, and that back turns into one again.
    """  #58 (line in Coconut source)

    @instance(tp)  #60 (line in Coconut source)
    class _Via():  #61 (line in Coconut source)
        @staticmethod  #62 (line in Coconut source)
        @_coconut_tco  #63 (line in Coconut source)
        def __arbitrary__(*args: T.Any) -> Gen[T.Any]:  #63 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(to, arbitrary(via(*args)))  #63 (line in Coconut source)


        @_coconut_tco  #65 (line in Coconut source)
        def __shrink__(self, *args: T.Any) -> _coconut.typing.Iterable[T.Any]:  #65 (line in Coconut source)
            return _coconut_tail_call_of(shrinkMap)(to, back, via(*args), self)  #65 (line in Coconut source)


# Numbers:



        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Gen": lambda: Gen, "_coconut": lambda: _coconut})  #65 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_via)  #54 (line in Coconut source)


@instance(FixedInt)  #71 (line in Coconut source)
class _FixedIntArbitrary(FixedInt):  #72 (line in Coconut source)
    @classmethod  #73 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def __arbitrary__(cls) -> Gen[T.Any]:  #74 (line in Coconut source)
        lo, hi = int(cls.__minBound__()), int(cls.__maxBound__())  #75 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(lambda n, r: cls(r.randint(max(lo, -n), min(hi, n)) if r.random() < 0.8 else r.randint(lo, hi)))  #76 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #78 (line in Coconut source)
        return (map)(type(self), shrinkIntegral(int(self)))  #78 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #78 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)

@instance(Natural)  #81 (line in Coconut source)
class _NaturalArbitrary(Natural):  #82 (line in Coconut source)
    @staticmethod  #83 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def __arbitrary__() -> Gen[T.Any]:  #84 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (Natural, 0, False)), arbitrary(int))  #84 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #86 (line in Coconut source)
        return (map)(Natural, shrinkIntegral(int(self)))  #86 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #86 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #86 (line in Coconut source)

@instance(Fixed)  #89 (line in Coconut source)
class _FixedArbitrary(Fixed):  #90 (line in Coconut source)
    @classmethod  #91 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def __arbitrary__(cls) -> Gen[T.Any]:  #92 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls.MkFixed, arbitrary(int))  #92 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #94 (line in Coconut source)
        return (map)(type(self).MkFixed, shrinkIntegral(self.__fromEnum__()))  #94 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #94 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

if TYPE_CHECKING:  #97 (line in Coconut source)
    _Ratio = _coconut.TypeAliasType("_Ratio", '(_coconut.typing.Tuple[int, Positive[int]])')  # type: _coconut.typing.TypeAlias  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    _Ratio = _coconut_type_alias('_Ratio', '(_coconut.typing.Tuple[int, Positive[int]])', _coconut.globals())  #97 (line in Coconut source)

if TYPE_CHECKING:  #98 (line in Coconut source)
    _Parts = _coconut.TypeAliasType("_Parts", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    _Parts = _coconut_type_alias('_Parts', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #98 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #100 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
        _coconut_match_check_0 = False  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #100 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #100 (line in Coconut source)
            n = _coconut_sentinel  #100 (line in Coconut source)
            d = _coconut_sentinel  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        if _coconut_match_args_len == 1:  #100 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #100 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #100 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0[0]  #100 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_0[1]  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)
        if _coconut_match_check_0:  #100 (line in Coconut source)
            n = _coconut_match_set_name_n  #100 (line in Coconut source)
            d = _coconut_match_set_name_d  #100 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #100 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_via(_Fraction, () => _Ratio, (def ((n, d)) => _Fraction(n, d.getPositive)), q => (q.numerator, Positive(q.denominator)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)
        if _coconut_match_check_0 is False:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('_via(_Fraction, () => _Ratio, (def ((n, d)) => _Fraction(n, d.getPositive)), q => (q.numerator, Positive(q.denominator)))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
        return _coconut_tail_call_of(_Fraction)(n, d.getPositive)  #100 (line in Coconut source)

_via(_Fraction, lambda: _Ratio, (((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), lambda q: (q.numerator, Positive(q.denominator)))  #100 (line in Coconut source)
if TYPE_CHECKING:  #101 (line in Coconut source)
    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #101 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        _coconut_match_check_1 = False  #101 (line in Coconut source)
        if TYPE_CHECKING:  #101 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #101 (line in Coconut source)
            x = _coconut_sentinel  #101 (line in Coconut source)
            y = _coconut_sentinel  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        if _coconut_match_args_len == 1:  #101 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #101 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #101 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1[1]  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_1 = True  #101 (line in Coconut source)
        if _coconut_match_check_1:  #101 (line in Coconut source)
            x = _coconut_match_set_name_x  #101 (line in Coconut source)
            y = _coconut_match_set_name_y  #101 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #101 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_via(complex, () => _Parts, (def ((x, y)) => complex(x, y)), z => (z.real, z.imag))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)
        if _coconut_match_check_1 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('_via(complex, () => _Parts, (def ((x, y)) => complex(x, y)), z => (z.real, z.imag))', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
        return _coconut_tail_call_of(complex)(x, y)  #101 (line in Coconut source)

_via(complex, lambda: _Parts, (((lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), lambda z: (z.real, z.imag))  #101 (line in Coconut source)


# Strings:


@instance(bytes)  #107 (line in Coconut source)
class _BytesArbitrary(bytes):  #108 (line in Coconut source)
    @staticmethod  #109 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def __arbitrary__() -> Gen[bytes]:  #110 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(lambda n, r: bytes((r.randrange(256) for _ in range(r.randint(0, n)))))  #110 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[bytes]:  #112 (line in Coconut source)
        return (map)(bytes, shrinkList(shrinkIntegral, list(self)))  #112 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #112 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #112 (line in Coconut source)

_via(CI, lambda a=str: a, mk, ((lambda _coconut_obj: _coconut_obj.original) if TYPE_CHECKING else _coconut.operator.attrgetter("original")))  #115 (line in Coconut source)


# Collections:


def _list_of(a: T.Any=int) -> T.Any:  #121 (line in Coconut source)
    return T.List[a]  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_of)  #121 (line in Coconut source)


_via(Seq, _list_of, lambda xs: Seq(*xs), toList)  #124 (line in Coconut source)
_via(DList, _list_of, _coconut_base_compose(tuple, (DList, 0, False)), toList)  #125 (line in Coconut source)
_via(_MultiSet.MultiSet, _list_of, _MultiSet.fromList, _MultiSet.toList)  #126 (line in Coconut source)
_via(_Heap.Heap, _list_of, _Heap.fromList, toList)  #127 (line in Coconut source)
_via(_Bimap.Bimap, lambda a=int, b=int: T.List[T.Tuple[a, b]], _Bimap.fromList, _Bimap.toList)  #128 (line in Coconut source)
_via(_OrdPSQ.OrdPSQ, lambda k=int, p=int, v=int: T.List[T.Tuple[k, p, v]], _OrdPSQ.fromList, _OrdPSQ.toList)  #129 (line in Coconut source)
if TYPE_CHECKING:  #130 (line in Coconut source)
    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(listArray((lo, lo + len(xs) - 1), xs)) for [lo, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #133 (line in Coconut source)
else:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #130 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        _coconut_match_check_2 = False  #130 (line in Coconut source)
        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_match_set_name_lo = _coconut_sentinel  #130 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #130 (line in Coconut source)
            lo = _coconut_sentinel  #130 (line in Coconut source)
            xs = _coconut_sentinel  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        if _coconut_match_args_len == 1:  #130 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #130 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #130 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_match_temp_2[0]  #130 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_2[1]  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_2 = True  #130 (line in Coconut source)
        if _coconut_match_check_2:  #130 (line in Coconut source)
            lo = _coconut_match_set_name_lo  #130 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #130 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #130 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((lo, xs)) => listArray((lo, lo + len(xs) - 1), xs)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)
        if _coconut_match_check_2 is False:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('(def ((lo, xs)) => listArray((lo, lo + len(xs) - 1), xs)),', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)
        return _coconut_tail_call_of(listArray)((lo, lo + len(xs) - 1), xs)  #133 (line in Coconut source)

_via(  #130 (line in Coconut source)
    Array,  #131 (line in Coconut source)
    lambda a=int: T.Tuple[int, T.List[a]],  #132 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(listArray((lo, lo + len(xs) - 1), xs)) for [lo, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #133 (line in Coconut source)
    lambda xs: (xs.arrBounds[0], toList(xs)))  #134 (line in Coconut source)


# Times:


_PICO = 10**12  #141 (line in Coconut source)
_DAY = 86400 * _PICO  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _picoseconds(low: int, high: int) -> Gen[int]:  #145 (line in Coconut source)
    """A length of time in a range, which is a whole number of seconds half of the time."""  #146 (line in Coconut source)
    return _coconut_tail_call_of(oneof)([  #147 (line in Coconut source)
        Gen(lambda _, r: r.randint(low // _PICO, high // _PICO) * _PICO),  #148 (line in Coconut source)
        Gen(lambda _, r: r.randint(low, high))])  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_picoseconds)  #145 (line in Coconut source)


def _shrink_picoseconds(pico: int) -> _coconut.typing.Iterable[int]:  #153 (line in Coconut source)
    """First to a whole number of seconds, and then to fewer of them."""  #154 (line in Coconut source)
    return (map)(_coconut_complex_partial(_coconut.operator.mul, {1: _PICO}, 2, ()), shrinkIntegral(pico // _PICO)) if pico % _PICO == 0 else (pico // _PICO * _PICO,)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_picoseconds)  #153 (line in Coconut source)


@instance(Day)  #158 (line in Coconut source)
class _DayArbitrary():  #159 (line in Coconut source)
    """Days in the decades around the start of 2000."""  #160 (line in Coconut source)

    @staticmethod  #162 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def __arbitrary__() -> Gen[Day]:  #163 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(lambda n, r: Day(_Y2K + r.randint(-n, n) * r.randint(1, 2 * n + 1)))  #163 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[Day]:  #165 (line in Coconut source)
        return (map)(_coconut_base_compose((_coconut_complex_partial(_coconut.operator.add, {1:  #165 (line in Coconut source)
            _Y2K}, 2, ())), (Day, 0, False)),  #166 (line in Coconut source)
            shrinkIntegral(T.cast(Day, self).toModifiedJulianDay - _Y2K))  #165 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #165 (line in Coconut source)

_Y2K = 51544  #170 (line in Coconut source)


@instance(DiffTime, NominalDiffTime)  #173 (line in Coconut source)
class _DiffTimeArbitrary():  #174 (line in Coconut source)
    @classmethod  #175 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    def __arbitrary__(cls) -> Gen[T.Any]:  #176 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(T.cast(T.Any, cls), sized(lambda n: _picoseconds(-n * 100 * _PICO, n * 100 * _PICO)))  #177 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #179 (line in Coconut source)
        return (map)(T.cast(T.Any, type(self)), _shrink_picoseconds(T.cast(DiffTime, self).picoseconds))  #180 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #180 (line in Coconut source)

@instance(UTCTime)  #183 (line in Coconut source)
class _UTCTimeArbitrary():  #184 (line in Coconut source)
    @staticmethod  #185 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def __arbitrary__() -> Gen[UTCTime]:  #186 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(UTCTime, arbitrary(Day), (fmap)(DiffTime, _picoseconds(0, _DAY - 1)))  #186 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[UTCTime]:  #188 (line in Coconut source)
        _coconut_where_day_0, _coconut_where_t_0 = T.cast(UTCTime, self)  #190 (line in Coconut source)


        return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (UTCTime(d, _coconut_where_t_0) for d in shrink(Day, _coconut_where_day_0)), lambda: (UTCTime(_coconut_where_day_0, u) for u in shrink(DiffTime, _coconut_where_t_0)))))  #189 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #188 (line in Coconut source)

@instance(TimeOfDay)  #193 (line in Coconut source)
class _TimeOfDayArbitrary():  #194 (line in Coconut source)
    @staticmethod  #195 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def __arbitrary__() -> Gen[TimeOfDay]:  #196 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(DiffTime, (timeToTimeOfDay, 0, False)), _picoseconds(0, _DAY - 1))  #196 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[TimeOfDay]:  #198 (line in Coconut source)
        return (map)(_coconut_base_compose(DiffTime, (timeToTimeOfDay, 0, False)), _shrink_picoseconds(timeOfDayToTime(T.cast(TimeOfDay, self)).picoseconds))  #199 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #199 (line in Coconut source)

@instance(TimeZone)  #202 (line in Coconut source)
class _TimeZoneArbitrary():  #203 (line in Coconut source)
    @staticmethod  #204 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def __arbitrary__() -> Gen[TimeZone]:  #205 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(minutesToTimeZone, choose((-12 * 60, 14 * 60)))  #205 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[TimeZone]:  #207 (line in Coconut source)
        return (map)(minutesToTimeZone, shrinkIntegral(T.cast(TimeZone, self).timeZoneMinutes))  #208 (line in Coconut source)


# Identifiers:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #208 (line in Coconut source)

@instance(UUID)  #214 (line in Coconut source)
class _UUIDArbitrary():  #215 (line in Coconut source)
    @staticmethod  #216 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    def __arbitrary__() -> Gen[UUID]:  #217 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(lambda _, r: UUID(r.getrandbits(128)))  #217 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[UUID]:  #219 (line in Coconut source)
        return ()  #219 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #219 (line in Coconut source)

if TYPE_CHECKING:  #222 (line in Coconut source)
    _Branch = _coconut.TypeAliasType("_Branch", 'NonEmpty[Natural]')  # type: _coconut.typing.TypeAlias  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    _Branch = _coconut_type_alias('_Branch', 'NonEmpty[Natural]', _coconut.globals())  #222 (line in Coconut source)


_via(Version, lambda: _Branch, lambda branch: Version([int(n) for n in toList(branch)], []), lambda v: NonEmpty(  #224 (line in Coconut source)
    Natural(v.versionBranch[0]), (map)(Natural, v.versionBranch[1:])))  #225 (line in Coconut source)


__all__: T.List[str] = []  #229 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #229 (line in Coconut source)
