#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4be96732

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Money/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Money: amounts of money that don't get lost, or mixed up with other currencies (the
safe-money package). Import it qualified:

    import prelude.Money as Money

    price = Money.dense_("USD", Fraction(341, 100))
    half = price * Fraction(1, 2)                          # exactly 1.705
    Money.discreteFromDense(Money.Round(), "cent", half)
    # == (Money.discrete("USD", "cent", 170), Money.dense_("USD", Fraction(1, 200)))

A Dense amount is a fraction, for calculations. A Discrete one is a whole number
of some unit, such as cents, which is what there really is. Going from one to the
other gives what's left over, too, so the sum of both is what there was.

In Haskell, the currency is part of an amount's type. Here it's a part of the
amount: adding dollars to euros raises a TypeError, and functions that make an
amount take its currency first. That's what Haskell has SomeDense, SomeDiscrete,
and SomeExchangeRate for, which aren't needed here. The types do have parameters,
so that pyright can check them: Dense[T.Literal["USD"]].
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import re as _re  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)
from decimal import Decimal as _Decimal  #25 (line in Coconut source)
from fractions import Fraction as _Fraction  #26 (line in Coconut source)

from prelude.base.deriving import deriving  #28 (line in Coconut source)
from prelude.base.deriving import Enum  #28 (line in Coconut source)
from prelude.base.deriving import Ord  #28 (line in Coconut source)
from prelude.base.deriving import Read  #28 (line in Coconut source)
from prelude.base.num import Rational  #29 (line in Coconut source)
from prelude.base.read import read  #30 (line in Coconut source)
from prelude.base.read import readParen  #30 (line in Coconut source)
from prelude.base.show import show  #31 (line in Coconut source)
from prelude.base.show import showParen  #31 (line in Coconut source)
from prelude.base.types import error  #32 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.Money.Currencies import scales as _scales  #33 (line in Coconut source)

# Scales:


def defineCurrency(  #38 (line in Coconut source)
    currency: str,  #39 (line in Coconut source)
    units: T.Mapping[str, _coconut.Union[int, Rational]],  #40 (line in Coconut source)
    smallest: _coconut.typing.Optional[str]=None  #41 (line in Coconut source)
    ) -> None:  #42 (line in Coconut source)
    """
    What instances of UnitScale and CurrencyScale do in Haskell: say how many of each
    unit there are in one of a currency, and which one is the smallest, if there's one.

        defineCurrency("PTS", {"point": 1, "half": 2}, "half")
    """  #48 (line in Coconut source)
    known: T.Dict[_coconut.typing.Optional[str], Rational] = {unit: _Fraction(n) for unit, n in units.items()}  #49 (line in Coconut source)
    _scales[currency] = (known if smallest is None else known | {None: known[smallest]})  # NOQA (a table of the whole program)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defineCurrency)  #38 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def scale(currency: str, unit: _coconut.typing.Optional[str]=None) -> Rational:  #55 (line in Coconut source)
    """
    scale :: GoodScale scale => proxy scale -> Scale
    -- how many of a unit (UnitScale), or of the smallest one (CurrencyScale),
    --  there are in one of a currency
    """  #60 (line in Coconut source)
    if unit in _scales.get(currency, {}):  #63 (line in Coconut source)
        return _scales[currency][unit]  #62 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Money: {_unknown(currency, unit)}")  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #55 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    def _unknown(currency: str, unit: _coconut.typing.Optional[str]) -> str:  #68 (line in Coconut source)

        if currency not in _scales:  #70 (line in Coconut source)
            return f"{currency} isn't a currency that's known (defineCurrency adds one)"  #71 (line in Coconut source)
        if unit is None:  #72 (line in Coconut source)
            return f"{currency} is not a currency with a canonical smallest unit, be explicit about the currency unit you want to use."  #73 (line in Coconut source)
        return f"{unit} isn't a unit of {currency}"  #74 (line in Coconut source)


#: a unit's name, a scale, or None for a currency's smallest unit
else:  #68 (line in Coconut source)
    @_coconut_match_params('0 currency, unit', {"currency": 'str', "unit": '_coconut.typing.Optional[str]', "return": 'str'})  #68 (line in Coconut source)
    def _unknown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("currency" not in _coconut_match_kwargs):  #70 (line in Coconut source)
                _coconut_match_set_name_currency = _coconut_match_args[0]  #70 (line in Coconut source)
                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                    _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                currency = _coconut_match_set_name_currency  #70 (line in Coconut source)
                if currency not in _scales:  #70 (line in Coconut source)

                    return f"{currency} isn't a currency that's known (defineCurrency adds one)"  #71 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut_match_check_0 = False  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("currency" not in _coconut_match_kwargs):  #72 (line in Coconut source)
                if _coconut_match_args[1] is None:  #72 (line in Coconut source)
                    _coconut_match_set_name_currency = _coconut_match_args[0]  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                currency = _coconut_match_set_name_currency  #72 (line in Coconut source)

                return f"{currency} is not a currency with a canonical smallest unit, be explicit about the currency unit you want to use."  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("currency" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("unit" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("currency")  #74 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("unit")  #74 (line in Coconut source)
                _coconut_match_set_name_currency = _coconut_match_temp_0  #74 (line in Coconut source)
                _coconut_match_set_name_unit = _coconut_match_temp_1  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                currency = _coconut_match_set_name_currency  #74 (line in Coconut source)
                unit = _coconut_match_set_name_unit  #74 (line in Coconut source)

                return f"{unit} isn't a unit of {currency}"  #74 (line in Coconut source)




        if _coconut_match_check_0 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unknown', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)




if TYPE_CHECKING:  #78 (line in Coconut source)
    Unit_ = _coconut.TypeAliasType("Unit_", '_coconut.typing.Union[str, int, Rational, None]')  # type: _coconut.typing.TypeAlias  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    Unit_ = _coconut_type_alias('Unit_', '_coconut.typing.Union[str, int, Rational, None]', _coconut.globals())  #78 (line in Coconut source)



if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _scale_of(currency: str, unit: Unit_) -> Rational:  #81 (line in Coconut source)

        if (isinstance)(unit, (int, _Fraction)):  #83 (line in Coconut source)
            n = unit  #83 (line in Coconut source)
            return _positive(_Fraction(n))  #83 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[str]  #84 (line in Coconut source)
        return scale(currency, T.cast(_coconut.Annotated['_coconut.typing.Optional[str]', _coconut_type_expr_0], unit))  #84 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 currency, unit', {"currency": 'str', "unit": 'Unit_', "return": 'Rational'})  #81 (line in Coconut source)
    def _scale_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #83 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_2  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                n = _coconut_match_set_name_n  #83 (line in Coconut source)
                if (isinstance)(n, (int, _Fraction)):  #83 (line in Coconut source)

                    return _coconut_tail_call_of(_positive)(_Fraction(n))  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut_match_check_1 = False  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("currency" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("unit" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("currency")  #84 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("unit")  #84 (line in Coconut source)
                _coconut_match_set_name_currency = _coconut_match_temp_3  #84 (line in Coconut source)
                _coconut_match_set_name_unit = _coconut_match_temp_4  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                currency = _coconut_match_set_name_currency  #84 (line in Coconut source)
                unit = _coconut_match_set_name_unit  #84 (line in Coconut source)

                _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[str]  #84 (line in Coconut source)
                return _coconut_tail_call_of(scale)(currency, T.cast(_coconut.Annotated['_coconut.typing.Optional[str]', _coconut_type_expr_0], unit))  #84 (line in Coconut source)



        if _coconut_match_check_1 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scale_of', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




@_coconut_tco  #87 (line in Coconut source)
def _positive(r: Rational) -> Rational:  #87 (line in Coconut source)
    if r > 0:  #88 (line in Coconut source)
        return r  #88 (line in Coconut source)
    return _coconut_tail_call_of(error)("Money: a scale or an exchange rate has to be more than zero")  #88 (line in Coconut source)


# Dense amounts:

#: what a number can be: not a float, as 0.1 isn't a tenth
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positive)  #87 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    Exact = _coconut.TypeAliasType("Exact", '_coconut.typing.Union[int, Rational, _Decimal]')  # type: _coconut.typing.TypeAlias  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    Exact = _coconut_type_alias('Exact', '_coconut.typing.Union[int, Rational, _Decimal]', _coconut.globals())  #94 (line in Coconut source)



if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def _exact(x: Exact) -> Rational:  #97 (line in Coconut source)

        if (isinstance)(x, (int, _Fraction, _Decimal)):  #99 (line in Coconut source)
            return _Fraction(x)  #99 (line in Coconut source)
        raise TypeError(  #101 (line in Coconut source)
            f"Money: {x!r} isn't an exact number, such as a Fraction or Decimal")  #102 (line in Coconut source)


else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Exact', "return": 'Rational'})  #97 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_2:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_2 = True  #99 (line in Coconut source)
            if _coconut_match_check_2:  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)
                if (isinstance)(x, (int, _Fraction, _Decimal)):  #99 (line in Coconut source)

                    return _coconut_tail_call_of(_Fraction)(x)  #99 (line in Coconut source)
                else:  #99 (line in Coconut source)
                    _coconut_match_check_2 = False  #99 (line in Coconut source)

        if not _coconut_match_check_2:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #100 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_2 = True  #100 (line in Coconut source)
            if _coconut_match_check_2:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)

                raise TypeError(  #101 (line in Coconut source)
                    f"Money: {x!r} isn't an exact number, such as a Fraction or Decimal")  #102 (line in Coconut source)



        if _coconut_match_check_2 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def _same(x: T.Any, y: T.Any) -> T.Any:  #106 (line in Coconut source)
        """The other amount, as a number, if it's of the same kind (or it's just a number)."""  #106 (line in Coconut source)

        _coconut_case_x_0 = x  #109 (line in Coconut source)
        _coconut_case_y_0 = y  #109 (line in Coconut source)
        if type(_coconut_case_x_0) is type(_coconut_case_y_0):  #109 (line in Coconut source)
            if _coconut_case_x_0[:-1] != _coconut_case_y_0[:-1]:  #110 (line in Coconut source)
                raise TypeError(f"Money: {_kind(_coconut_case_x_0)} and {_kind(_coconut_case_y_0)} aren't the same")  #111 (line in Coconut source)
            return _coconut_case_y_0[-1]  #112 (line in Coconut source)
        _coconut_case_x_1 = x  #113 (line in Coconut source)
        _coconut_case_y_1 = y  #113 (line in Coconut source)
        if (isinstance)(_coconut_case_x_1, Dense):  #113 (line in Coconut source)
            return _exact(_coconut_case_y_1)  #113 (line in Coconut source)
        _coconut_case_y_2 = _coconut_sentinel  #114 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_y_2, int):  #114 (line in Coconut source)
            return _coconut_case_y_2  #114 (line in Coconut source)
        _coconut_case_y_3 = _coconut_sentinel  #115 (line in Coconut source)
        raise TypeError(f"Money: a Discrete amount is a whole number, and {_coconut_case_y_3!r} isn't")  #116 (line in Coconut source)


else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #106 (line in Coconut source)
    def _same(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """The other amount, as a number, if it's of the same kind (or it's just a number)."""  #106 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_3:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #109 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_8  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_3 = True  #109 (line in Coconut source)
            if _coconut_match_check_3:  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                y = _coconut_match_set_name_y  #109 (line in Coconut source)
                if type(x) is type(y):  #109 (line in Coconut source)

                    if x[:-1] != y[:-1]:  #110 (line in Coconut source)
                        raise TypeError(f"Money: {_kind(x)} and {_kind(y)} aren't the same")  #111 (line in Coconut source)
                    return y[-1]  #112 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_3 = False  #109 (line in Coconut source)

        if not _coconut_match_check_3:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #113 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #113 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #113 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_10  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_3 = True  #113 (line in Coconut source)
            if _coconut_match_check_3:  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)
                y = _coconut_match_set_name_y  #113 (line in Coconut source)
                if (isinstance)(x, Dense):  #113 (line in Coconut source)

                    return _coconut_tail_call_of(_exact)(y)  #113 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    _coconut_match_check_3 = False  #113 (line in Coconut source)

        if not _coconut_match_check_3:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #114 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_11  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_3 = True  #114 (line in Coconut source)
            if _coconut_match_check_3:  #114 (line in Coconut source)
                y = _coconut_match_set_name_y  #114 (line in Coconut source)
                if (_coconut.isinstance)(y, int):  #114 (line in Coconut source)

                    return y  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_3 = False  #114 (line in Coconut source)

        if not _coconut_match_check_3:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #115 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_12  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_3 = True  #115 (line in Coconut source)
            if _coconut_match_check_3:  #115 (line in Coconut source)
                y = _coconut_match_set_name_y  #115 (line in Coconut source)

                raise TypeError(f"Money: a Discrete amount is a whole number, and {y!r} isn't")  #116 (line in Coconut source)



        if _coconut_match_check_3 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _same', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




def _kind(x: T.Any) -> str:  #119 (line in Coconut source)
    return " ".join(_coconut.map(str, x[:-1]))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind)  #119 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #123 (line in Coconut source)
if TYPE_CHECKING:  #123 (line in Coconut source)
    class _coconut_data_fields_Dense(_coconut.data_ops, _coconut.data_own.lt, _coconut.typing.Tuple['_coconut_typevar_C_0', 'Rational'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0]):  #123 (line in Coconut source)
        __match_args__ = ('denseCurrency', 'denseAmount')  #123 (line in Coconut source)
        def __new__(cls, denseCurrency: '_coconut_typevar_C_0', denseAmount: 'Rational'):  #123 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #123 (line in Coconut source)
        @_coconut.property  #123 (line in Coconut source)
        def denseCurrency(self) -> '_coconut_typevar_C_0':  #123 (line in Coconut source)
            raise _coconut.NotImplementedError()  #123 (line in Coconut source)
        @_coconut.property  #123 (line in Coconut source)
        def denseAmount(self) -> 'Rational':  #123 (line in Coconut source)
            raise _coconut.NotImplementedError()  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    class _coconut_data_fields_Dense(_coconut.NamedTuple("Dense", [("denseCurrency", '_coconut_typevar_C_0'), ("denseAmount", 'Rational')]), _coconut.typing.Generic[_coconut_typevar_C_0]):  #123 (line in Coconut source)
        __slots__ = ()  #123 (line in Coconut source)
@derive_data_methods  #122 (line in Coconut source)
class Dense(_coconut_data_fields_Dense[_coconut_typevar_C_0], _coconut.typing.Generic[_coconut_typevar_C_0]):  #123 (line in Coconut source)
    """
    data Dense (currency :: Symbol)
    -- an amount of any fraction. Amounts of a currency can be added and
    --  compared, and multiplied by numbers; a number that's added is one of the
    --  same currency, as Haskell's literals are
    """  #129 (line in Coconut source)

    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('denseCurrency', 'denseAmount')  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        denseCurrency: _coconut_typevar_C_0  #123 (line in Coconut source)
        denseAmount: Rational  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (denseCurrency, denseAmount,) = _coconut.data_field_getters(2)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)

    @_coconut_tco  #131 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #131 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(d, f"Dense {show(self.denseCurrency)} {_ratio(self.denseAmount)}")  #132 (line in Coconut source)


    @_coconut_tco  #134 (line in Coconut source)
    def __add__(self, other: _coconut.typing.Union[Dense[_coconut_typevar_C_0], Exact]) -> Dense[_coconut_typevar_C_0]:  #134 (line in Coconut source)
        return _coconut_tail_call_of(Dense)(self.denseCurrency, self.denseAmount + _same(self, other))  #135 (line in Coconut source)


    def __radd__(self, other: Exact) -> Dense[_coconut_typevar_C_0]:  #137 (line in Coconut source)
        return self + other  #137 (line in Coconut source)


    @_coconut_tco  #139 (line in Coconut source)
    def __sub__(self, other: _coconut.typing.Union[Dense[_coconut_typevar_C_0], Exact]) -> Dense[_coconut_typevar_C_0]:  #139 (line in Coconut source)
        return _coconut_tail_call_of(Dense)(self.denseCurrency, self.denseAmount - _same(self, other))  #140 (line in Coconut source)


    @_coconut_tco  #142 (line in Coconut source)
    def __mul__(self, other: Exact) -> Dense[_coconut_typevar_C_0]:  #142 (line in Coconut source)
        return _coconut_tail_call_of(Dense)(self.denseCurrency, self.denseAmount * _exact(other))  #143 (line in Coconut source)


    def __rmul__(self, other: Exact) -> Dense[_coconut_typevar_C_0]:  #145 (line in Coconut source)
        return self * other  #145 (line in Coconut source)


    @_coconut_tco  #147 (line in Coconut source)
    def __neg__(self) -> Dense[_coconut_typevar_C_0]:  #147 (line in Coconut source)
        return _coconut_tail_call_of(Dense)(self.denseCurrency, -self.denseAmount)  #147 (line in Coconut source)


    @_coconut_tco  #149 (line in Coconut source)
    def __abs__(self) -> Dense[_coconut_typevar_C_0]:  #149 (line in Coconut source)
        return _coconut_tail_call_of(Dense)(self.denseCurrency, abs(self.denseAmount))  #149 (line in Coconut source)


    def __bool__(self) -> bool:  #151 (line in Coconut source)
        return self.denseAmount != 0  #151 (line in Coconut source)


    def __lt__(self, other: Dense[_coconut_typevar_C_0]) -> bool:  #153 (line in Coconut source)
        return self.denseAmount < _same(self, other)  #153 (line in Coconut source)


    @staticmethod  #155 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Dense[str], str])]:  #156 (line in Coconut source)
        return _coconut_tail_call_of(_reads)(  #157 (line in Coconut source)
            "Dense", 1, r"(-?\d+)%([1-9]\d*)", lambda c, n, m: Dense(c, _Fraction(n, m)), s)  #158 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('denseCurrency', 'denseAmount'))  #157 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def _shown(d: int, s: str) -> _coconut.typing.Callable[[str], str]:  #162 (line in Coconut source)
    return _coconut_tail_call_of(showParen)(d > 10, (_coconut_left_section(_coconut.operator.add, s)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #162 (line in Coconut source)


def _ratio(r: Rational) -> str:  #165 (line in Coconut source)
    return f"{r.numerator}%{r.denominator}"  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _reads(  #168 (line in Coconut source)
    name: str,  #169 (line in Coconut source)
    currencies: int,  #170 (line in Coconut source)
    numbers: str,  #171 (line in Coconut source)
    make: _coconut.typing.Callable[..., T.Any],  #172 (line in Coconut source)
    s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #173 (line in Coconut source)
    """What's shown as a name, currencies, and some numbers, and what comes after it."""  #175 (line in Coconut source)
    _coconut_where_quoted_0 = currencies * r' ("(?:[^"\\]|\\.)*")'  #187 (line in Coconut source)
    _coconut_where_pattern_0 = _re.compile(fr"\s*{name}{_coconut_where_quoted_0} {numbers}")  #188 (line in Coconut source)


    return _coconut_tail_call_of(readParen(False, lambda text: [(  #176 (line in Coconut source)
            make(  #178 (line in Coconut source)
                *map(read, found.groups()[:currencies]),  #179 (line in Coconut source)
                *map(int, found.groups()[currencies:])),  #180 (line in Coconut source)
            text[found.end():])  #182 (line in Coconut source)
        for found in [_coconut_where_pattern_0.match(text),]  #184 (line in Coconut source)
        if found])  #185 (line in Coconut source)
        )(s)  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads)  #168 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def dense(currency: _coconut_typevar_C_1, amount: Exact) -> Maybe[Dense[_coconut_typevar_C_1]]:  #191 (line in Coconut source)
    """
    dense :: Rational -> Maybe (Dense currency)
    -- (a Fraction's denominator can't be 0, so this is always Just)
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(Just)(dense_(currency, amount))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dense)  #191 (line in Coconut source)


_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def dense_(currency: _coconut_typevar_C_2, amount: Exact) -> Dense[_coconut_typevar_C_2]:  #199 (line in Coconut source)
    """
    dense' :: Rational -> Dense currency
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(Dense)(currency, _exact(amount))  #203 (line in Coconut source)


# Discrete amounts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dense_)  #199 (line in Coconut source)


_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #210 (line in Coconut source)
if TYPE_CHECKING:  #210 (line in Coconut source)
    class _coconut_data_fields_Discrete(_coconut.data_ops, _coconut.data_own.lt, _coconut.typing.Tuple['_coconut_typevar_C_3', 'Rational', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_3]):  #210 (line in Coconut source)
        __match_args__ = ('discreteCurrency', 'discreteScale', 'discreteAmount')  #210 (line in Coconut source)
        def __new__(cls, discreteCurrency: '_coconut_typevar_C_3', discreteScale: 'Rational', discreteAmount: 'int'):  #210 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def discreteCurrency(self) -> '_coconut_typevar_C_3':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def discreteScale(self) -> 'Rational':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
        @_coconut.property  #210 (line in Coconut source)
        def discreteAmount(self) -> 'int':  #210 (line in Coconut source)
            raise _coconut.NotImplementedError()  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    class _coconut_data_fields_Discrete(_coconut.NamedTuple("Discrete", [("discreteCurrency", '_coconut_typevar_C_3'), ("discreteScale", 'Rational'), ("discreteAmount", 'int')]), _coconut.typing.Generic[_coconut_typevar_C_3]):  #210 (line in Coconut source)
        __slots__ = ()  #210 (line in Coconut source)
@derive_data_methods  #209 (line in Coconut source)
class Discrete(_coconut_data_fields_Discrete[_coconut_typevar_C_3], _coconut.typing.Generic[_coconut_typevar_C_3]):  #210 (line in Coconut source)
    """
    data Discrete' (currency :: Symbol) (scale :: (Nat, Nat))
    -- a whole number of a unit, of which there are discreteScale in one of the
    --  currency. It's made by discrete, which takes the unit's name
    """  #215 (line in Coconut source)

    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('discreteCurrency', 'discreteScale', 'discreteAmount')  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        discreteCurrency: _coconut_typevar_C_3  #210 (line in Coconut source)
        discreteScale: Rational  #210 (line in Coconut source)
        discreteAmount: int  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (discreteCurrency, discreteScale, discreteAmount,) = _coconut.data_field_getters(3)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)

    @_coconut_tco  #217 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #217 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(  #217 (line in Coconut source)
            d,  #218 (line in Coconut source)
            f"Discrete {show(self.discreteCurrency)} {_ratio(self.discreteScale)} {self.discreteAmount}")  #219 (line in Coconut source)


    @_coconut_tco  #222 (line in Coconut source)
    def __add__(self, other: _coconut.typing.Union[Discrete[_coconut_typevar_C_3], int]) -> Discrete[_coconut_typevar_C_3]:  #222 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(self.discreteAmount + _same(self, other))  #223 (line in Coconut source)


    def __radd__(self, other: int) -> Discrete[_coconut_typevar_C_3]:  #225 (line in Coconut source)
        return self + other  #225 (line in Coconut source)


    @_coconut_tco  #227 (line in Coconut source)
    def __sub__(self, other: _coconut.typing.Union[Discrete[_coconut_typevar_C_3], int]) -> Discrete[_coconut_typevar_C_3]:  #227 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(self.discreteAmount - _same(self, other))  #228 (line in Coconut source)


    @_coconut_tco  #230 (line in Coconut source)
    def __mul__(self, other: int) -> Discrete[_coconut_typevar_C_3]:  #230 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(self.discreteAmount * _whole(other))  #231 (line in Coconut source)


    def __rmul__(self, other: int) -> Discrete[_coconut_typevar_C_3]:  #233 (line in Coconut source)
        return self * other  #233 (line in Coconut source)


    def __divmod__(self, other: _coconut.typing.Union[Discrete[_coconut_typevar_C_3], int]) -> (_coconut.typing.Tuple[Discrete[_coconut_typevar_C_3], Discrete[_coconut_typevar_C_3]]):  #235 (line in Coconut source)
        _coconut_where_quotient_0, _coconut_where_rest_0 = divmod(self.discreteAmount, _same(self, other))  #237 (line in Coconut source)

        return (self._with(_coconut_where_quotient_0), self._with(_coconut_where_rest_0))  #236 (line in Coconut source)


    def __floordiv__(  #239 (line in Coconut source)
        self,  #240 (line in Coconut source)
        other: _coconut.typing.Union[Discrete[_coconut_typevar_C_3], int]  #241 (line in Coconut source)
        ) -> Discrete[_coconut_typevar_C_3]:  #242 (line in Coconut source)
        return divmod(self, other)[0]  #242 (line in Coconut source)


    def __mod__(self, other: _coconut.typing.Union[Discrete[_coconut_typevar_C_3], int]) -> Discrete[_coconut_typevar_C_3]:  #244 (line in Coconut source)
        return divmod(self, other)[1]  #244 (line in Coconut source)


    @_coconut_tco  #246 (line in Coconut source)
    def __neg__(self) -> Discrete[_coconut_typevar_C_3]:  #246 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(-self.discreteAmount)  #246 (line in Coconut source)


    @_coconut_tco  #248 (line in Coconut source)
    def __abs__(self) -> Discrete[_coconut_typevar_C_3]:  #248 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(abs(self.discreteAmount))  #248 (line in Coconut source)


    def __bool__(self) -> bool:  #250 (line in Coconut source)
        return self.discreteAmount != 0  #250 (line in Coconut source)


    def __lt__(self, other: Discrete[_coconut_typevar_C_3]) -> bool:  #252 (line in Coconut source)
        return self.discreteAmount < _same(self, other)  #253 (line in Coconut source)


    @staticmethod  #255 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Discrete[str], str])]:  #256 (line in Coconut source)
        return _coconut_tail_call_of(_reads)(  #256 (line in Coconut source)
            "Discrete",  #257 (line in Coconut source)
            1,  #258 (line in Coconut source)
            r"([1-9]\d*)%([1-9]\d*) (-?\d+)",  #259 (line in Coconut source)
            lambda c, n, m, amount: Discrete(c, _Fraction(n, m), amount),  #260 (line in Coconut source)
            s)  #261 (line in Coconut source)


    @_coconut_tco  #264 (line in Coconut source)
    def _with(self, amount: int) -> Discrete[_coconut_typevar_C_3]:  #264 (line in Coconut source)
        return _coconut_tail_call_of(Discrete)(self.discreteCurrency, self.discreteScale, amount)  #265 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('discreteCurrency', 'discreteScale', 'discreteAmount'))  #265 (line in Coconut source)

def _whole(n: int) -> int:  #268 (line in Coconut source)
    if not (_coconut.isinstance)(n, int):  #269 (line in Coconut source)
        raise TypeError(  #270 (line in Coconut source)
            f"Money: a Discrete amount is a whole number, so it can't be multiplied by {n!r} (denseFromDiscrete makes one that can)")  #271 (line in Coconut source)
    return n  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #268 (line in Coconut source)


_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", bound='str', infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def discrete(currency: _coconut_typevar_C_4, unit: Unit_, amount: int) -> Discrete[_coconut_typevar_C_4]:  #276 (line in Coconut source)
    """
    discrete :: GoodScale scale => Integer -> Discrete' currency scale
    -- of a unit, which is its name, a scale, or None for the smallest one
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(Discrete)(currency, _scale_of(currency, unit), _whole(amount))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discrete)  #276 (line in Coconut source)


_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def denseFromDiscrete(x: Discrete[_coconut_typevar_C_5]) -> Dense[_coconut_typevar_C_5]:  #284 (line in Coconut source)
    """
    denseFromDiscrete :: GoodScale scale => Discrete' currency scale -> Dense currency
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(Dense)(x.discreteCurrency, x.discreteAmount / x.discreteScale)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(denseFromDiscrete)  #284 (line in Coconut source)


@deriving(Ord, Enum, Read)  #291 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Approximation'))  #292 (line in Coconut source)
class _coconut_union_Approximation(_coconut.union_base):  #292 (line in Coconut source)
    """
    data Approximation = Round | Floor | Ceiling | Truncate | HalfEven | HalfAwayFromZero
    -- how to get a whole number: the nearest one (and the even one if two are),
    --  the one below, above, or toward zero, or the nearest one and the one away
    --  from zero if two are
    """  #298 (line in Coconut source)
    __slots__ = ()  #292 (line in Coconut source)
    if TYPE_CHECKING:  #292 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Round], _coconut.typing.Type[Floor], _coconut.typing.Type[Ceiling], _coconut.typing.Type[Truncate], _coconut.typing.Type[HalfEven], _coconut.typing.Type[HalfAwayFromZero]], ...]]'  #292 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Approximation]]'  #292 (line in Coconut source)
    else:  #292 (line in Coconut source)
        _coconut_union_variants = ('Round', 'Floor', 'Ceiling', 'Truncate', 'HalfEven', 'HalfAwayFromZero')  #292 (line in Coconut source)
class Round(_coconut_union_Approximation, _coconut.collections.namedtuple("Round", ()), _coconut.union_variant):  #299 (line in Coconut source)
    __slots__ = ()  #299 (line in Coconut source)
    _coconut_is_data = True  #299 (line in Coconut source)
    __match_args__ = ()  #299 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #299 (line in Coconut source)
    def __eq__(self, other):  #299 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #299 (line in Coconut source)
    def __hash__(self):  #299 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #299 (line in Coconut source)
    if not TYPE_CHECKING:  #299 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #299 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #299 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #299 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #299 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #299 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #299 (line in Coconut source)

class Floor(_coconut_union_Approximation, _coconut.collections.namedtuple("Floor", ()), _coconut.union_variant):  #300 (line in Coconut source)
    __slots__ = ()  #300 (line in Coconut source)
    _coconut_is_data = True  #300 (line in Coconut source)
    __match_args__ = ()  #300 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #300 (line in Coconut source)
    def __eq__(self, other):  #300 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #300 (line in Coconut source)
    def __hash__(self):  #300 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #300 (line in Coconut source)
    if not TYPE_CHECKING:  #300 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #300 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #300 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #300 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #300 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #300 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #300 (line in Coconut source)

class Ceiling(_coconut_union_Approximation, _coconut.collections.namedtuple("Ceiling", ()), _coconut.union_variant):  #301 (line in Coconut source)
    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ()  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)

class Truncate(_coconut_union_Approximation, _coconut.collections.namedtuple("Truncate", ()), _coconut.union_variant):  #302 (line in Coconut source)
    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ()  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)

class HalfEven(_coconut_union_Approximation, _coconut.collections.namedtuple("HalfEven", ()), _coconut.union_variant):  #303 (line in Coconut source)
    __slots__ = ()  #303 (line in Coconut source)
    _coconut_is_data = True  #303 (line in Coconut source)
    __match_args__ = ()  #303 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #303 (line in Coconut source)
    def __eq__(self, other):  #303 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #303 (line in Coconut source)
    def __hash__(self):  #303 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #303 (line in Coconut source)
    if not TYPE_CHECKING:  #303 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #303 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #303 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #303 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #303 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #303 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #303 (line in Coconut source)

class HalfAwayFromZero(_coconut_union_Approximation, _coconut.collections.namedtuple("HalfAwayFromZero", ()), _coconut.union_variant):  #304 (line in Coconut source)
    __slots__ = ()  #304 (line in Coconut source)
    _coconut_is_data = True  #304 (line in Coconut source)
    __match_args__ = ()  #304 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #304 (line in Coconut source)
    def __eq__(self, other):  #304 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #304 (line in Coconut source)
    def __hash__(self):  #304 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #304 (line in Coconut source)
    if not TYPE_CHECKING:  #304 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #304 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #304 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #304 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #304 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #304 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #304 (line in Coconut source)



if TYPE_CHECKING:  #292 (line in Coconut source)
    Approximation: _coconut.typing.TypeAlias = Round | Floor | Ceiling | Truncate | HalfEven | HalfAwayFromZero  #292 (line in Coconut source)
else:  #292 (line in Coconut source)
    _coconut_union_Approximation.__union_variants__ = (Round, Floor, Ceiling, Truncate, HalfEven, HalfAwayFromZero)  #292 (line in Coconut source)
    _coconut_union_Approximation.__union__ = _coconut_union_Approximation  #292 (line in Coconut source)
    Approximation = _coconut_union_Approximation  #292 (line in Coconut source)

if TYPE_CHECKING:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def approximate(how: Approximation, r: Rational) -> int:  #307 (line in Coconut source)
        """
    approximate :: Approximation -> Rational -> Integer
    """  #307 (line in Coconut source)

        if _coconut.isinstance(how, Floor):  #312 (line in Coconut source)
            return r.__floor__()  #312 (line in Coconut source)
        if _coconut.isinstance(how, Ceiling):  #313 (line in Coconut source)
            return r.__ceil__()  #313 (line in Coconut source)
        if _coconut.isinstance(how, Truncate):  #314 (line in Coconut source)
            return r.__trunc__()  #314 (line in Coconut source)
        if _coconut.isinstance(how, HalfAwayFromZero):  #315 (line in Coconut source)
            return ((abs(r) + _Fraction(1, 2)).__floor__() * (-1 if r < 0 else 1))  #316 (line in Coconut source)
        return round(r)  #318 (line in Coconut source)


else:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    @_coconut_match_params('1 how, r', {"how": 'Approximation', "r": 'Rational', "return": 'int'})  #307 (line in Coconut source)
    def approximate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)
        """
    approximate :: Approximation -> Rational -> Integer
    """  #307 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #307 (line in Coconut source)
        if not _coconut_match_check_4:  #312 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #312 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #312 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #312 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Floor):  #312 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Floor, 'Floor', 0)  #312 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_14  #312 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_4 = True  #312 (line in Coconut source)
            if _coconut_match_check_4:  #312 (line in Coconut source)
                r = _coconut_match_set_name_r  #312 (line in Coconut source)

                return _coconut_tail_call_of(r.__floor__)()  #312 (line in Coconut source)

        if not _coconut_match_check_4:  #313 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #313 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #313 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Ceiling):  #313 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_16, Ceiling, 'Ceiling', 0)  #313 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_17  #313 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_4 = True  #313 (line in Coconut source)
            if _coconut_match_check_4:  #313 (line in Coconut source)
                r = _coconut_match_set_name_r  #313 (line in Coconut source)

                return _coconut_tail_call_of(r.__ceil__)()  #313 (line in Coconut source)

        if not _coconut_match_check_4:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #314 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #314 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Truncate):  #314 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_19, Truncate, 'Truncate', 0)  #314 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_20  #314 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_4 = True  #314 (line in Coconut source)
            if _coconut_match_check_4:  #314 (line in Coconut source)
                r = _coconut_match_set_name_r  #314 (line in Coconut source)

                return _coconut_tail_call_of(r.__trunc__)()  #314 (line in Coconut source)

        if not _coconut_match_check_4:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #315 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, HalfAwayFromZero):  #315 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_22, HalfAwayFromZero, 'HalfAwayFromZero', 0)  #315 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_23  #315 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_4 = True  #315 (line in Coconut source)
            if _coconut_match_check_4:  #315 (line in Coconut source)
                r = _coconut_match_set_name_r  #315 (line in Coconut source)

                return ((abs(r) + _Fraction(1, 2)).__floor__() * (-1 if r < 0 else 1))  #316 (line in Coconut source)

        if not _coconut_match_check_4:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #318 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_25  #318 (line in Coconut source)
                if not _coconut_match_kwargs:  #318 (line in Coconut source)
                    _coconut_match_check_4 = True  #318 (line in Coconut source)
            if _coconut_match_check_4:  #318 (line in Coconut source)
                r = _coconut_match_set_name_r  #318 (line in Coconut source)

                return round(r)  #318 (line in Coconut source)



        if _coconut_match_check_4 is False:  #307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def approximate', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)




_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", bound='str', infer_variance=True)  #321 (line in Coconut source)

def discreteFromDense(  #321 (line in Coconut source)
    how: Approximation,  #322 (line in Coconut source)
    unit: Unit_,  #323 (line in Coconut source)
    x: Dense[_coconut_typevar_C_6]) -> (  #324 (line in Coconut source)
    _coconut.typing.Tuple[Discrete[_coconut_typevar_C_6], Dense[_coconut_typevar_C_6]]):  #325 (line in Coconut source)
    """
    discreteFromDense :: GoodScale scale => Approximation -> Dense currency -> (Discrete' currency scale, Dense currency)
    -- as much of a unit as there is, and what's left
    """  #329 (line in Coconut source)
    _coconut_where_size_0 = _scale_of(x.denseCurrency, unit)  #331 (line in Coconut source)
    _coconut_where_found_0 = Discrete(x.denseCurrency, _coconut_where_size_0, approximate(how, x.denseAmount * _coconut_where_size_0))  #332 (line in Coconut source)


    # Exchange rates:


    return (_coconut_where_found_0, x - denseFromDiscrete(_coconut_where_found_0))  #330 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(discreteFromDense)  #321 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #339 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #339 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #355 (line in Coconut source)
if TYPE_CHECKING:  #339 (line in Coconut source)
    class _coconut_data_fields_ExchangeRate(_coconut.data_own.lt, _coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_B_0', 'Rational'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #339 (line in Coconut source)
        __match_args__ = ('exchangeRateSrcCurrency', 'exchangeRateDstCurrency', 'exchangeRateToRational')  #339 (line in Coconut source)
        def __new__(cls,  #339 (line in Coconut source)
            exchangeRateSrcCurrency: '_coconut_typevar_A_0',  #340 (line in Coconut source)
            exchangeRateDstCurrency: '_coconut_typevar_B_0',  #341 (line in Coconut source)
            exchangeRateToRational: 'Rational'):  #342 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #339 (line in Coconut source)
        @_coconut.property  #339 (line in Coconut source)
        def exchangeRateSrcCurrency(self) -> '_coconut_typevar_A_0':  #339 (line in Coconut source)
            raise _coconut.NotImplementedError()  #339 (line in Coconut source)
        @_coconut.property  #339 (line in Coconut source)
        def exchangeRateDstCurrency(self) -> '_coconut_typevar_B_0':  #339 (line in Coconut source)
            raise _coconut.NotImplementedError()  #339 (line in Coconut source)
        @_coconut.property  #339 (line in Coconut source)
        def exchangeRateToRational(self) -> 'Rational':  #339 (line in Coconut source)
            raise _coconut.NotImplementedError()  #339 (line in Coconut source)
else:  #339 (line in Coconut source)
    class _coconut_data_fields_ExchangeRate(_coconut.NamedTuple("ExchangeRate", [("exchangeRateSrcCurrency", '_coconut_typevar_A_0'), ("exchangeRateDstCurrency", '_coconut_typevar_B_0'), ("exchangeRateToRational", 'Rational')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #339 (line in Coconut source)
        __slots__ = ()  #339 (line in Coconut source)
@derive_data_methods  #338 (line in Coconut source)
class ExchangeRate(_coconut_data_fields_ExchangeRate[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #339 (line in Coconut source)
    """
    data ExchangeRate (src :: Symbol) (dst :: Symbol)
    -- what to multiply an amount of one currency by for another one. They're a
    --  Category: andThen(x, y) goes by way of the currency between them
    """  #348 (line in Coconut source)

    __slots__ = ()  #339 (line in Coconut source)
    _coconut_is_data = True  #339 (line in Coconut source)
    __match_args__ = ('exchangeRateSrcCurrency', 'exchangeRateDstCurrency', 'exchangeRateToRational')  #339 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #339 (line in Coconut source)
    def __eq__(self, other):  #339 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #339 (line in Coconut source)
    def __hash__(self):  #339 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #339 (line in Coconut source)
    if not TYPE_CHECKING:  #339 (line in Coconut source)
        exchangeRateSrcCurrency: _coconut_typevar_A_0  #339 (line in Coconut source)
        exchangeRateDstCurrency: _coconut_typevar_B_0  #339 (line in Coconut source)
        exchangeRateToRational: Rational  #339 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #339 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #339 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #339 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #339 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #339 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #339 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exchangeRateSrcCurrency, exchangeRateDstCurrency, exchangeRateToRational,) = _coconut.data_field_getters(3)  #339 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #339 (line in Coconut source)

    @_coconut_tco  #350 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #350 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(  #350 (line in Coconut source)
            d,  #351 (line in Coconut source)
            f"ExchangeRate {show(self.exchangeRateSrcCurrency)} {show(self.exchangeRateDstCurrency)} {_ratio(self.exchangeRateToRational)}")  #352 (line in Coconut source)


    @_coconut_tco  #355 (line in Coconut source)
    def __andThen__(self, other: ExchangeRate[_coconut_typevar_B_0, _coconut_typevar_C_7], /) -> ExchangeRate[_coconut_typevar_A_0, _coconut_typevar_C_7]:  #355 (line in Coconut source)
        if self.exchangeRateDstCurrency != other.exchangeRateSrcCurrency:  #356 (line in Coconut source)
            raise TypeError(f"Money: {_kind(self)} and {_kind(other)} can't be joined")  #357 (line in Coconut source)
        return _coconut_tail_call_of(ExchangeRate)(  #358 (line in Coconut source)
            self.exchangeRateSrcCurrency,  #359 (line in Coconut source)
            other.exchangeRateDstCurrency,  #360 (line in Coconut source)
            self.exchangeRateToRational * other.exchangeRateToRational)  #361 (line in Coconut source)


    def __lt__(self, other: ExchangeRate[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> bool:  #364 (line in Coconut source)
        return self.exchangeRateToRational < _same(self, other)  #365 (line in Coconut source)


    @staticmethod  #367 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[ExchangeRate[str, str], str])]:  #368 (line in Coconut source)
        return _coconut_tail_call_of(_reads)(  #368 (line in Coconut source)
            "ExchangeRate",  #369 (line in Coconut source)
            2,  #370 (line in Coconut source)
            r"([1-9]\d*)%([1-9]\d*)",  #371 (line in Coconut source)
            lambda a, b, n, m: ExchangeRate(a, b, _Fraction(n, m)),  #372 (line in Coconut source)
            s)  #373 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exchangeRateSrcCurrency', 'exchangeRateDstCurrency', 'exchangeRateToRational'))  #368 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #377 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #381 (line in Coconut source)
def exchangeRate(src: _coconut_typevar_A_1, dst: _coconut_typevar_B_1, rate: Exact) -> Maybe[ExchangeRate[_coconut_typevar_A_1, _coconut_typevar_B_1]]:  #377 (line in Coconut source)
    """
    exchangeRate :: Rational -> Maybe (ExchangeRate src dst)
    -- Nothing if it isn't more than zero
    """  #381 (line in Coconut source)
    if rate > 0:  #382 (line in Coconut source)
        return _coconut_tail_call_of(Just)(ExchangeRate(src, dst, _exact(rate)))  #382 (line in Coconut source)
    return nothing  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exchangeRate)  #377 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #385 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #385 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def exchangeRate_(src: _coconut_typevar_A_2, dst: _coconut_typevar_B_2, rate: Exact) -> ExchangeRate[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #385 (line in Coconut source)
    """
    exchangeRate' :: Rational -> ExchangeRate src dst
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(ExchangeRate)(src, dst, _positive(_exact(rate)))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exchangeRate_)  #385 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #392 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #392 (line in Coconut source)

@_coconut_tco  #395 (line in Coconut source)
def exchangeRateRecip(rate: ExchangeRate[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> ExchangeRate[_coconut_typevar_B_3, _coconut_typevar_A_3]:  #392 (line in Coconut source)
    """
    exchangeRateRecip :: ExchangeRate a b -> ExchangeRate b a
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(ExchangeRate)(  #396 (line in Coconut source)
        rate.exchangeRateDstCurrency,  #397 (line in Coconut source)
        rate.exchangeRateSrcCurrency,  #398 (line in Coconut source)
        1 / rate.exchangeRateToRational)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exchangeRateRecip)  #392 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #403 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #403 (line in Coconut source)

@_coconut_tco  #406 (line in Coconut source)
def exchange(rate: ExchangeRate[_coconut_typevar_A_4, _coconut_typevar_B_4], x: Dense[_coconut_typevar_A_4]) -> Dense[_coconut_typevar_B_4]:  #403 (line in Coconut source)
    """
    exchange :: ExchangeRate src dst -> Dense src -> Dense dst
    """  #406 (line in Coconut source)
    if x.denseCurrency != rate.exchangeRateSrcCurrency:  #407 (line in Coconut source)
        raise TypeError(f"Money: {_kind(rate)} can't exchange {_kind(x)}")  #408 (line in Coconut source)
    return _coconut_tail_call_of(Dense)(  #409 (line in Coconut source)
        rate.exchangeRateDstCurrency, x.denseAmount * rate.exchangeRateToRational)  #410 (line in Coconut source)


# Decimals:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exchange)  #403 (line in Coconut source)


class Separators(_coconut.NamedTuple("Separators", [("decimals", 'str'), ("thousands", 'Maybe[str]')])):  #417 (line in Coconut source)
    """
    data Separators
    -- made by mkSeparators, or one of these:
    """  #421 (line in Coconut source)


    __slots__ = ()  #417 (line in Coconut source)
    _coconut_is_data = True  #417 (line in Coconut source)
    __match_args__ = ('decimals', 'thousands')  #417 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #417 (line in Coconut source)
    def __eq__(self, other):  #417 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #417 (line in Coconut source)
    def __hash__(self):  #417 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #417 (line in Coconut source)
    if not TYPE_CHECKING:  #417 (line in Coconut source)
        decimals: str  #417 (line in Coconut source)
        thousands: Maybe[str]  #417 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #417 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #417 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #417 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #417 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #417 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decimals, thousands,) = _coconut.data_field_getters(2)  #417 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #417 (line in Coconut source)
    def __new__(cls, decimals: str, thousands: Maybe[str]=nothing):  #417 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (decimals, thousands))  #417 (line in Coconut source)
    if not TYPE_CHECKING:  #417 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #417 (line in Coconut source)
        _field_defaults = {"thousands": __new__.__defaults__[0]}  #417 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decimals', 'thousands'))  #417 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def mkSeparators(decimals: str, thousands: Maybe[str]) -> Maybe[Separators]:  #424 (line in Coconut source)
    """
    mkSeparators :: Char -> Maybe Char -> Maybe Separators
    -- Nothing if they're the same, digits, or control characters
    """  #428 (line in Coconut source)
    def _coconut_where_is_fine_0(c: str) -> bool:  #431 (line in Coconut source)
        return len(c) == 1 and c not in "0123456789" and not (  #434 (line in Coconut source)
            c < " " or "\x7f" <= c < "\xa0")  #435 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_is_fine_0, None, lambda: {"str": lambda: str, "bool": lambda: bool})  #434 (line in Coconut source)


    if _coconut_where_is_fine_0(decimals) and all((_coconut_where_is_fine_0(c) and c != decimals for c in thousands)):  #431 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Separators(decimals, thousands))  #430 (line in Coconut source)
    return nothing  #432 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSeparators)  #424 (line in Coconut source)


separatorsComma = Separators(",")  #439 (line in Coconut source)
separatorsCommaDot = Separators(",", Just("."))  #440 (line in Coconut source)
separatorsCommaNarrownbsp = Separators(",", Just("\u202f"))  #441 (line in Coconut source)
separatorsCommaNbsp = Separators(",", Just("\xa0"))  #442 (line in Coconut source)
separatorsCommaThinsp = Separators(",", Just("\u2009"))  #443 (line in Coconut source)
separatorsCommaSpace = Separators(",", Just(" "))  #444 (line in Coconut source)
separatorsDot = Separators(".")  #445 (line in Coconut source)
separatorsDotComma = Separators(".", Just(","))  #446 (line in Coconut source)
separatorsDotNarrownbsp = Separators(".", Just("\u202f"))  #447 (line in Coconut source)
separatorsDotThinsp = Separators(".", Just("\u2009"))  #448 (line in Coconut source)
separatorsDotNbsp = Separators(".", Just("\xa0"))  #449 (line in Coconut source)
separatorsDotSpace = Separators(".", Just(" "))  #450 (line in Coconut source)


class DecimalConf(_coconut.NamedTuple("DecimalConf", [("decimalConf_separators", 'Separators'), ("decimalConf_leadingPlus", 'bool'), ("decimalConf_digits", 'int'), ("decimalConf_scale", 'Rational')])):  #453 (line in Coconut source)
    """
    data DecimalConf = DecimalConf {decimalConf_separators :: Separators, decimalConf_leadingPlus :: Bool, decimalConf_digits :: Word8, decimalConf_scale :: Scale}
    -- with a + before an amount that's more than zero, with so many digits after
    --  the point, and in the unit of which so many are one of the currency
    """  #463 (line in Coconut source)
    __slots__ = ()  #453 (line in Coconut source)
    _coconut_is_data = True  #453 (line in Coconut source)
    __match_args__ = ('decimalConf_separators', 'decimalConf_leadingPlus', 'decimalConf_digits', 'decimalConf_scale')  #453 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #453 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #453 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #453 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #453 (line in Coconut source)
    def __eq__(self, other):  #453 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #453 (line in Coconut source)
    def __hash__(self):  #453 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #453 (line in Coconut source)
    if not TYPE_CHECKING:  #453 (line in Coconut source)
        decimalConf_separators: Separators  #453 (line in Coconut source)
        decimalConf_leadingPlus: bool  #453 (line in Coconut source)
        decimalConf_digits: int  #453 (line in Coconut source)
        decimalConf_scale: Rational  #453 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #453 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #453 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #453 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #453 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #453 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decimalConf_separators, decimalConf_leadingPlus, decimalConf_digits, decimalConf_scale,) = _coconut.data_field_getters(4)  #453 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #453 (line in Coconut source)
    def __new__(cls,  #453 (line in Coconut source)
        decimalConf_separators: Separators=separatorsDot,  #454 (line in Coconut source)
        decimalConf_leadingPlus: bool=False,  #455 (line in Coconut source)
        decimalConf_digits: int=2,  #456 (line in Coconut source)
        decimalConf_scale: Rational=_Fraction(1)):  #457 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (decimalConf_separators, decimalConf_leadingPlus, decimalConf_digits, decimalConf_scale))  #453 (line in Coconut source)
    if not TYPE_CHECKING:  #453 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #453 (line in Coconut source)
        _field_defaults = {"decimalConf_separators": __new__.__defaults__[0], "decimalConf_leadingPlus": __new__.__defaults__[1], "decimalConf_digits": __new__.__defaults__[2], "decimalConf_scale": __new__.__defaults__[3]}  #453 (line in Coconut source)
    __record_syntax__ = True  #464 (line in Coconut source)


    #: defaultDecimalConf :: DecimalConf
    #: -- such as 1.23 or -1234567.89
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decimalConf_separators', 'decimalConf_leadingPlus', 'decimalConf_digits', 'decimalConf_scale'))  #464 (line in Coconut source)

defaultDecimalConf = DecimalConf()  #469 (line in Coconut source)


def rationalToDecimal(conf: DecimalConf, how: Approximation, r: Rational) -> str:  #472 (line in Coconut source)
    """
    rationalToDecimal :: DecimalConf -> Approximation -> Rational -> Text
    """  #475 (line in Coconut source)
    _coconut_where_digits_0 = conf.decimalConf_digits  #481 (line in Coconut source)
    _coconut_where_n_0 = approximate(how, r * conf.decimalConf_scale * 10**_coconut_where_digits_0)  #482 (line in Coconut source)
    _coconut_where_whole_0, _coconut_where_part_0 = divmod(abs(_coconut_where_n_0), 10**_coconut_where_digits_0)  #483 (line in Coconut source)


    return "".join([  #476 (line in Coconut source)
        "-" if _coconut_where_n_0 < 0 else "+" if _coconut_where_n_0 > 0 and conf.decimalConf_leadingPlus else "",  #477 (line in Coconut source)
        _with_thousands(conf.decimalConf_separators, str(_coconut_where_whole_0)),  #478 (line in Coconut source)
        f"{conf.decimalConf_separators.decimals}{_coconut_where_part_0:0{_coconut_where_digits_0}}" if _coconut_where_digits_0 else ""])  #479 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rationalToDecimal)  #472 (line in Coconut source)


if TYPE_CHECKING:  #486 (line in Coconut source)
    def _with_thousands(separators: Separators, digits: str) -> str:  #486 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #488 (line in Coconut source)
        if _coconut.isinstance(separators, Separators) and _coconut.isinstance(separators.thousands, Just) and _coconut.bool():  #488 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(Just)(separators.thousands))[0]  #488 (line in Coconut source)
            return f"{int(digits):,}".replace(",", c)  #488 (line in Coconut source)
        return digits  #489 (line in Coconut source)


else:  #486 (line in Coconut source)
    @_coconut_match_params('1 separators, digits', {"separators": 'Separators', "digits": 'str', "return": 'str'})  #486 (line in Coconut source)
    def _with_thousands(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #486 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #486 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #486 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #486 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #486 (line in Coconut source)
        if not _coconut_match_check_5:  #488 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #488 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("digits" in _coconut_match_kwargs)):  #488 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #488 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("digits")  #488 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Separators):  #488 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Separators and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, Separators, 'Separators', 2)  #488 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_27  #488 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #488 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28[1]  #488 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_29, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #488 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #488 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #488 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_30[0]  #488 (line in Coconut source)
                                if not _coconut_match_kwargs:  #488 (line in Coconut source)
                                    _coconut_match_check_5 = True  #488 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #488 (line in Coconut source)
                                _coconut_match_check_5 = None  #488 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_29, Just, 'Just', 1, ())  #488 (line in Coconut source)
            if _coconut_match_check_5:  #488 (line in Coconut source)
                c = _coconut_match_set_name_c  #488 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #488 (line in Coconut source)

                return f"{int(digits):,}".replace(",", c)  #488 (line in Coconut source)

        if not _coconut_match_check_5:  #489 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #489 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("digits" in _coconut_match_kwargs)):  #489 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("digits")  #489 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_temp_31  #489 (line in Coconut source)
                if not _coconut_match_kwargs:  #489 (line in Coconut source)
                    _coconut_match_check_5 = True  #489 (line in Coconut source)
            if _coconut_match_check_5:  #489 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #489 (line in Coconut source)

                return digits  #489 (line in Coconut source)



        if not _coconut_match_check_5:  #486 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_thousands', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_0)  #486 (line in Coconut source)




@_coconut_tco  #492 (line in Coconut source)
def rationalFromDecimal(conf: DecimalConf, s: str) -> Maybe[Rational]:  #492 (line in Coconut source)
    """
    rationalFromDecimal :: DecimalConf -> Text -> Maybe Rational
    -- with a sign or not. If there's a thousands separator, it has to be everywhere
    --  that rationalToDecimal writes it
    """  #497 (line in Coconut source)
    separators = conf.decimalConf_separators  #498 (line in Coconut source)
    sign, unsigned = (s[0], s[1:]) if s[:1] in ("-", "+") and s else ("", s)  #499 (line in Coconut source)
    whole, point, part = unsigned.partition(separators.decimals)  #500 (line in Coconut source)
    _coconut_case_match_to_0 = _joined(separators.thousands, whole)  #501 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #502 (line in Coconut source)
    if TYPE_CHECKING:  #502 (line in Coconut source)
        _coconut_match_set_name_digits = _coconut.unmatched  #502 (line in Coconut source)
        digits = _coconut.unmatched  #502 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #502 (line in Coconut source)
        _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #502 (line in Coconut source)
        if _coconut_match_temp_32 is not None:  #502 (line in Coconut source)
            _coconut_match_set_name_digits = _coconut_match_temp_32[0]  #502 (line in Coconut source)
            _coconut_case_match_check_0 = True  #502 (line in Coconut source)
    if _coconut_case_match_check_0:  #502 (line in Coconut source)
        digits = _coconut_match_set_name_digits  #502 (line in Coconut source)
    if _coconut_case_match_check_0 and not (_is_number(digits) and (_is_number(part) or not point)):  #502 (line in Coconut source)
        _coconut_case_match_check_0 = False  #502 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #502 (line in Coconut source)
        if TYPE_CHECKING:  #502 (line in Coconut source)
            assert _is_number(digits) and (_is_number(part) or not point)  #502 (line in Coconut source)
        found = (  #503 (line in Coconut source)
            _Fraction(int(digits + part), 10**len(part)) / conf.decimalConf_scale)  #504 (line in Coconut source)
        return _coconut_tail_call_of(Just)(-found if sign == "-" else found)  #506 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #507 (line in Coconut source)
        return nothing  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rationalFromDecimal)  #492 (line in Coconut source)


if TYPE_CHECKING:  #511 (line in Coconut source)
    @_coconut_tco  #511 (line in Coconut source)
    def _joined(separator: Maybe[str], whole: str) -> Maybe[str]:  #511 (line in Coconut source)
        """The digits without the thousands separators, if they're where they should be."""  #511 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #514 (line in Coconut source)
        if _coconut.isinstance(separator, Just):  #514 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(Just)(separator))[0]  #514 (line in Coconut source)
            first, *groups = whole.split(c)  #515 (line in Coconut source)
            return (  #516 (line in Coconut source)
                Just("".join([first, *groups]))  #517 (line in Coconut source)
                if 1 <= len(first) <= 3 and all((len(x) == 3 for x in groups))  #518 (line in Coconut source)
                else nothing)  #519 (line in Coconut source)
        return Just(whole)  #521 (line in Coconut source)


else:  #511 (line in Coconut source)
    @_coconut_tco  #511 (line in Coconut source)
    @_coconut_match_params('1 separator, whole', {"separator": 'Maybe[str]', "whole": 'str', "return": 'Maybe[str]'})  #511 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #511 (line in Coconut source)
        """The digits without the thousands separators, if they're where they should be."""  #511 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #511 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #511 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #511 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #511 (line in Coconut source)
        if not _coconut_match_check_6:  #514 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #514 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("whole" in _coconut_match_kwargs)):  #514 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #514 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("whole")  #514 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #514 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Just, 'Just', 1)  # type: _coconut_matched_fields  #514 (line in Coconut source)
                    _coconut_match_set_name_whole = _coconut_match_temp_34  #514 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #514 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_35[0]  #514 (line in Coconut source)
                        if not _coconut_match_kwargs:  #514 (line in Coconut source)
                            _coconut_match_check_6 = True  #514 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #514 (line in Coconut source)
                        _coconut_match_check_6 = None  #514 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_33, Just, 'Just', 1, ())  #514 (line in Coconut source)
            if _coconut_match_check_6:  #514 (line in Coconut source)
                c = _coconut_match_set_name_c  #514 (line in Coconut source)
                whole = _coconut_match_set_name_whole  #514 (line in Coconut source)

                first, *groups = whole.split(c)  #515 (line in Coconut source)
                if 1 <= len(first) <= 3 and all((len(x) == 3 for x in groups)):  #518 (line in Coconut source)
                    return _coconut_tail_call_of(Just)("".join([first, *groups]))  #517 (line in Coconut source)
                return nothing  #519 (line in Coconut source)

        if not _coconut_match_check_6:  #521 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #521 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("whole" in _coconut_match_kwargs)):  #521 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("whole")  #521 (line in Coconut source)
                _coconut_match_set_name_whole = _coconut_match_temp_36  #521 (line in Coconut source)
                if not _coconut_match_kwargs:  #521 (line in Coconut source)
                    _coconut_match_check_6 = True  #521 (line in Coconut source)
            if _coconut_match_check_6:  #521 (line in Coconut source)
                whole = _coconut_match_set_name_whole  #521 (line in Coconut source)

                return _coconut_tail_call_of(Just)(whole)  #521 (line in Coconut source)



        if not _coconut_match_check_6:  #511 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_1)  #511 (line in Coconut source)




@_coconut_tco  #524 (line in Coconut source)
def _is_number(s: str) -> bool:  #524 (line in Coconut source)
    if TYPE_CHECKING:  #524 (line in Coconut source)
        return s.isascii() and s.isdigit()  #524 (line in Coconut source)
    else:  #524 (line in Coconut source)
        _coconut_tail_operand_0 = s.isascii()  #524 (line in Coconut source)
        if not _coconut_tail_operand_0:  #524 (line in Coconut source)
            return _coconut_tail_operand_0  #524 (line in Coconut source)
        return _coconut_tail_call_of(s.isdigit)()  #524 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_number)  #524 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def denseToDecimal(conf: DecimalConf, how: Approximation, x: Dense[T.Any]) -> str:  #527 (line in Coconut source)
    """
    denseToDecimal :: DecimalConf -> Approximation -> Dense currency -> Text
    """  #530 (line in Coconut source)
    return _coconut_tail_call_of(rationalToDecimal)(conf, how, x.denseAmount)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(denseToDecimal)  #527 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def discreteToDecimal(conf: DecimalConf, how: Approximation, x: Discrete[T.Any]) -> str:  #534 (line in Coconut source)
    """
    discreteToDecimal :: GoodScale scale => DecimalConf -> Approximation -> Discrete' currency scale -> Text
    -- as the same Dense amount would be: what unit it has doesn't matter
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(denseToDecimal)(conf, how, denseFromDiscrete(x))  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discreteToDecimal)  #534 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def exchangeRateToDecimal(  #542 (line in Coconut source)
    conf: DecimalConf,  #543 (line in Coconut source)
    how: Approximation,  #544 (line in Coconut source)
    x: ExchangeRate[T.Any, T.Any]  #545 (line in Coconut source)
    ) -> str:  #546 (line in Coconut source)
    """
    exchangeRateToDecimal :: DecimalConf -> Approximation -> ExchangeRate src dst -> Text
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(rationalToDecimal)(conf, how, x.exchangeRateToRational)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exchangeRateToDecimal)  #542 (line in Coconut source)


_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #553 (line in Coconut source)

@_coconut_tco  #556 (line in Coconut source)
def denseFromDecimal(conf: DecimalConf, currency: _coconut_typevar_C_8, s: str) -> Maybe[Dense[_coconut_typevar_C_8]]:  #553 (line in Coconut source)
    """
    denseFromDecimal :: DecimalConf -> Text -> Maybe (Dense currency)
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(rationalFromDecimal(conf, s).__fmap__)(lambda r: Dense(currency, r))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(denseFromDecimal)  #553 (line in Coconut source)


_coconut_typevar_C_9 = _coconut.typing.TypeVar("_coconut_typevar_C_9", bound='str', infer_variance=True)  #560 (line in Coconut source)

@_coconut_tco  #569 (line in Coconut source)
def discreteFromDecimal(  #560 (line in Coconut source)
    conf: DecimalConf,  #561 (line in Coconut source)
    currency: _coconut_typevar_C_9,  #562 (line in Coconut source)
    unit: Unit_,  #563 (line in Coconut source)
    s: str  #564 (line in Coconut source)
    ) -> Maybe[Discrete[_coconut_typevar_C_9]]:  #565 (line in Coconut source)
    """
    discreteFromDecimal :: GoodScale scale => DecimalConf -> Text -> Maybe (Discrete' currency scale)
    -- Nothing if it isn't a whole number of the unit
    """  #569 (line in Coconut source)
    return _coconut_tail_call_of(denseFromDecimal(conf, currency, s).__bind__)(lambda x: _if_exact(  #570 (line in Coconut source)
        discreteFromDense(Truncate(), unit, x)))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discreteFromDecimal)  #560 (line in Coconut source)


if TYPE_CHECKING:  #575 (line in Coconut source)
    _coconut_typevar_C_10 = _coconut.typing.TypeVar("_coconut_typevar_C_10", infer_variance=True)  #575 (line in Coconut source)
    @_coconut_tco  #575 (line in Coconut source)
    def _if_exact(found: (_coconut.typing.Tuple[Discrete[_coconut_typevar_C_10], Dense[_coconut_typevar_C_10]])) -> Maybe[Discrete[_coconut_typevar_C_10]]:  #575 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #577 (line in Coconut source)
        _coconut_case_item_0 = found  #577 (line in Coconut source)
        if _coconut.bool():  #577 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #577 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #577 (line in Coconut source)
            x = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #577 (line in Coconut source)
            rest = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #577 (line in Coconut source)
            if not rest:  #577 (line in Coconut source)
                return Just(x)  #577 (line in Coconut source)
        return nothing  #578 (line in Coconut source)


else:  #575 (line in Coconut source)
    @_coconut_tco  #575 (line in Coconut source)
    @_coconut_match_params('1 found')  #575 (line in Coconut source)
    def _if_exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #575 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #575 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #575 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #575 (line in Coconut source)
        if not _coconut_match_check_7:  #577 (line in Coconut source)
            if _coconut_match_args_len == 1:  #577 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #577 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 2):  #577 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37[0]  #577 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_37[1]  #577 (line in Coconut source)
                    if not _coconut_match_kwargs:  #577 (line in Coconut source)
                        _coconut_match_check_7 = True  #577 (line in Coconut source)
            if _coconut_match_check_7:  #577 (line in Coconut source)
                x = _coconut_match_set_name_x  #577 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #577 (line in Coconut source)
                if not rest:  #577 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #577 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, rest) if not rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #577 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #577 (line in Coconut source)
                else:  #577 (line in Coconut source)
                    _coconut_match_check_7 = False  #577 (line in Coconut source)

        if not _coconut_match_check_7:  #578 (line in Coconut source)
            if _coconut_match_args_len == 1:  #578 (line in Coconut source)
                if not _coconut_match_kwargs:  #578 (line in Coconut source)
                    _coconut_match_check_7 = True  #578 (line in Coconut source)
            if _coconut_match_check_7:  #578 (line in Coconut source)

                return nothing  #578 (line in Coconut source)



        if _coconut_match_check_7 is False:  #575 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _if_exact[C]', _coconut_match_args, _coconut_match_kwargs)  #575 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #581 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #581 (line in Coconut source)

@_coconut_tco  #589 (line in Coconut source)
def exchangeRateFromDecimal(  #581 (line in Coconut source)
    conf: DecimalConf,  #582 (line in Coconut source)
    src: _coconut_typevar_A_5,  #583 (line in Coconut source)
    dst: _coconut_typevar_B_5,  #584 (line in Coconut source)
    s: str  #585 (line in Coconut source)
    ) -> Maybe[ExchangeRate[_coconut_typevar_A_5, _coconut_typevar_B_5]]:  #586 (line in Coconut source)
    """
    exchangeRateFromDecimal :: DecimalConf -> Text -> Maybe (ExchangeRate src dst)
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(rationalFromDecimal(conf, s).__bind__)(_coconut_partial(exchangeRate, src, dst))  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exchangeRateFromDecimal)  #581 (line in Coconut source)


__all__ = [  #593 (line in Coconut source)
    "Dense",  #594 (line in Coconut source)
    "dense",  #595 (line in Coconut source)
    "dense_",  #596 (line in Coconut source)
    "denseFromDiscrete",  #597 (line in Coconut source)
    "denseFromDecimal",  #598 (line in Coconut source)
    "denseToDecimal",  #599 (line in Coconut source)
    "Discrete",  #600 (line in Coconut source)
    "discrete",  #601 (line in Coconut source)
    "discreteFromDense",  #602 (line in Coconut source)
    "discreteFromDecimal",  #603 (line in Coconut source)
    "discreteToDecimal",  #604 (line in Coconut source)
    "scale",  #605 (line in Coconut source)
    "defineCurrency",  #606 (line in Coconut source)
    "ExchangeRate",  #607 (line in Coconut source)
    "exchangeRate",  #608 (line in Coconut source)
    "exchangeRate_",  #609 (line in Coconut source)
    "exchange",  #610 (line in Coconut source)
    "exchangeRateRecip",  #611 (line in Coconut source)
    "exchangeRateFromDecimal",  #612 (line in Coconut source)
    "exchangeRateToDecimal",  #613 (line in Coconut source)
    "Approximation",  #614 (line in Coconut source)
    "Round",  #615 (line in Coconut source)
    "Floor",  #616 (line in Coconut source)
    "Ceiling",  #617 (line in Coconut source)
    "Truncate",  #618 (line in Coconut source)
    "HalfEven",  #619 (line in Coconut source)
    "HalfAwayFromZero",  #620 (line in Coconut source)
    "approximate",  #621 (line in Coconut source)
    "rationalToDecimal",  #622 (line in Coconut source)
    "rationalFromDecimal",  #623 (line in Coconut source)
    "DecimalConf",  #624 (line in Coconut source)
    "defaultDecimalConf",  #625 (line in Coconut source)
    "Separators",  #626 (line in Coconut source)
    "mkSeparators",  #627 (line in Coconut source)
    "separatorsComma",  #628 (line in Coconut source)
    "separatorsCommaDot",  #629 (line in Coconut source)
    "separatorsCommaNarrownbsp",  #630 (line in Coconut source)
    "separatorsCommaNbsp",  #631 (line in Coconut source)
    "separatorsCommaThinsp",  #632 (line in Coconut source)
    "separatorsCommaSpace",  #633 (line in Coconut source)
    "separatorsDot",  #634 (line in Coconut source)
    "separatorsDotComma",  #635 (line in Coconut source)
    "separatorsDotNarrownbsp",  #636 (line in Coconut source)
    "separatorsDotThinsp",  #637 (line in Coconut source)
    "separatorsDotNbsp",  #638 (line in Coconut source)
    "separatorsDotSpace"]  #639 (line in Coconut source)
