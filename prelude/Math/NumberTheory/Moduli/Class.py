#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1caffe3d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Moduli/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Moduli.Class (from arithmoi): Data.Mod's residues, by any modulus.

In Haskell, a Mod has its modulus in its type, and a SomeMod can have any. Here, a Mod does what
both do (see Data.Mod), and SomeMod is another name for it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from fractions import Fraction as _Fraction  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.Data.Mod import invertMod  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Mod import Mod  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Mod import _coconut_op_U5e_U25  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Mod import unMod  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Multiplicative import invertGroup  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Multiplicative import isMultElement  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Multiplicative import MultMod  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.num import recip  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)


SomeMod = Mod  #21 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def modulo(n: int, m: int) -> Mod:  #24 (line in Coconut source)
    """
    modulo :: Integer -> Natural -> SomeMod
    -- 3 `modulo` 10 is Mod(3, 10)
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(Mod)(n, m)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modulo)  #24 (line in Coconut source)


def getVal(x: Mod) -> int:  #32 (line in Coconut source)
    """
    getVal :: Mod m -> Integer
    getNatVal :: Mod m -> Natural
    """  #36 (line in Coconut source)
    return x.unMod  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getVal)  #32 (line in Coconut source)


def getMod(x: Mod) -> int:  #40 (line in Coconut source)
    """
    getMod :: KnownNat m => Mod m -> Integer
    getNatMod :: KnownNat m => Mod m -> Natural
    -- the modulus
    """  #45 (line in Coconut source)
    return x.modulus  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMod)  #40 (line in Coconut source)


getNatVal = getVal  #49 (line in Coconut source)
getNatMod = getMod  #50 (line in Coconut source)


def powMod(x: Mod, n: int) -> Mod:  #53 (line in Coconut source)
    """
    powMod :: (KnownNat m, Integral a) => Mod m -> a -> Mod m
    powMod = (^%)
    """  #57 (line in Coconut source)
    return x**n  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(powMod)  #53 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def invertSomeMod(x: _coconut.typing.Union[Mod, int, _Fraction]) -> Maybe[T.Any]:  #61 (line in Coconut source)
        """
    invertSomeMod :: SomeMod -> Maybe SomeMod
    -- of a Mod, or of an ordinary number
    """  #61 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Mod, _coconut.typing.cast(Mod, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #67 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #67 (line in Coconut source)
            _coconut_case_x_0 = x  #67 (line in Coconut source)
            return invertMod(_coconut_case_x_0)  #67 (line in Coconut source)
        r = x  #68 (line in Coconut source)
        return Just(recip(_Fraction(r)))  #68 (line in Coconut source)


else:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[Mod, int, _Fraction]', "return": 'Maybe[T.Any]'})  #61 (line in Coconut source)
    def invertSomeMod(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
        """
    invertSomeMod :: SomeMod -> Maybe SomeMod
    -- of a Mod, or of an ordinary number
    """  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #61 (line in Coconut source)
        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #67 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Mod):  #67 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)

                return _coconut_tail_call_of(invertMod)(x)  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #68 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_1  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                r = _coconut_match_set_name_r  #68 (line in Coconut source)

                return _coconut_tail_call_of(Just)(recip(_Fraction(r)))  #68 (line in Coconut source)



        if _coconut_match_check_0 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def invertSomeMod', _coconut_match_args, _coconut_match_kwargs)  #61 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #71 (line in Coconut source)

def powSomeMod(x: _coconut_typevar_A_0, n: int) -> _coconut_typevar_A_0:  #71 (line in Coconut source)
    """
    powSomeMod :: Integral a => SomeMod -> a -> SomeMod
    """  #74 (line in Coconut source)
    return x**n  # type: ignore  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(powSomeMod)  #71 (line in Coconut source)


__all__ = ["_coconut_op_U5e_U25",  #78 (line in Coconut source)
    "Mod",  #80 (line in Coconut source)
    "getVal",  #81 (line in Coconut source)
    "getNatVal",  #82 (line in Coconut source)
    "getMod",  #83 (line in Coconut source)
    "getNatMod",  #84 (line in Coconut source)
    "invertMod",  #85 (line in Coconut source)
    "unMod",  #86 (line in Coconut source)
    "powMod",  #87 (line in Coconut source)
    "MultMod",  #88 (line in Coconut source)
    "isMultElement",  #89 (line in Coconut source)
    "invertGroup",  #90 (line in Coconut source)
    "SomeMod",  #91 (line in Coconut source)
    "modulo",  #92 (line in Coconut source)
    "invertSomeMod",  #93 (line in Coconut source)
    "powSomeMod"]  #94 (line in Coconut source)
