#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f8465df

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Math/NumberTheory/RootsOfUnity.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.RootsOfUnity (from arithmoi): the complex numbers with a power that's 1.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import cmath as _cmath  #5 (line in Coconut source)
from fractions import Fraction as _Fraction  #6 (line in Coconut source)


class RootOfUnity(_coconut.NamedTuple("RootOfUnity", [("fromRootOfUnity", '_Fraction')])):  #9 (line in Coconut source)
    """
    newtype RootOfUnity = RootOfUnity { fromRootOfUnity :: Rational }
    -- e ** (2 * pi * i * q), for a q from 0 up to 1. As a Monoid, they're multiplied.
    """  #13 (line in Coconut source)

    __slots__ = ()  #9 (line in Coconut source)
    _coconut_is_data = True  #9 (line in Coconut source)
    __match_args__ = ('fromRootOfUnity',)  #9 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #9 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #9 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #9 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #9 (line in Coconut source)
    def __eq__(self, other):  #9 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #9 (line in Coconut source)
    def __hash__(self):  #9 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #9 (line in Coconut source)
    if not TYPE_CHECKING:  #9 (line in Coconut source)
        fromRootOfUnity: _Fraction  #9 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #9 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #9 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #9 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #9 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #9 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromRootOfUnity,) = _coconut.data_field_getters(1)  #9 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #9 (line in Coconut source)

    @_coconut_tco  #15 (line in Coconut source)
    def __mappend__(self, other: RootOfUnity) -> RootOfUnity:  #15 (line in Coconut source)
        return _coconut_tail_call_of(toRootOfUnity)(  #15 (line in Coconut source)
            self.fromRootOfUnity + other.fromRootOfUnity)  #16 (line in Coconut source)


    @_coconut_tco  #19 (line in Coconut source)
    def __stimes__(self, n: int) -> RootOfUnity:  #19 (line in Coconut source)
        return _coconut_tail_call_of(toRootOfUnity)(self.fromRootOfUnity * n)  #19 (line in Coconut source)


    @staticmethod  #21 (line in Coconut source)
    def __mempty__() -> RootOfUnity:  #22 (line in Coconut source)
        return RootOfUnity(_Fraction(0))  #22 (line in Coconut source)


    def __show__(self) -> str:  #24 (line in Coconut source)
        _coconut_where_q_0 = 2 * self.fromRootOfUnity  #30 (line in Coconut source)
        _coconut_where_n_0, _coconut_where_d_0 = _coconut_where_q_0.numerator, _coconut_where_q_0.denominator  #31 (line in Coconut source)


        return ("1" if _coconut_where_n_0 == 0  #25 (line in Coconut source)
            else "-1" if _coconut_where_d_0 == 1  #26 (line in Coconut source)
            else f"e^(πi/{_coconut_where_d_0})" if _coconut_where_n_0 == 1  #27 (line in Coconut source)
            else f"e^({_coconut_where_n_0}πi/{_coconut_where_d_0})")  #28 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromRootOfUnity',))  #31 (line in Coconut source)

def toRootOfUnity(q: _coconut.typing.Union[int, _Fraction]) -> RootOfUnity:  #34 (line in Coconut source)
    """
    toRootOfUnity :: Rational -> RootOfUnity
    -- e ** (2 * pi * i * q)
    """  #38 (line in Coconut source)
    return RootOfUnity(_Fraction(q) % 1)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRootOfUnity)  #34 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def toComplex(root: RootOfUnity) -> complex:  #42 (line in Coconut source)
        """
    toComplex :: Floating a => RootOfUnity -> Complex a
    -- without a rounding error for the fourth roots
    """  #42 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #42 (line in Coconut source)
            if _coconut.isinstance(root, RootOfUnity):  #42 (line in Coconut source)
                pass  #42 (line in Coconut source)
            else:  #42 (line in Coconut source)
                _coconut.match_must_be_total(root)  #42 (line in Coconut source)
        if _coconut.isinstance(root, RootOfUnity):  #48 (line in Coconut source)
            _coconut_case_q_0 = root.fromRootOfUnity  #48 (line in Coconut source)
            if 4 * _coconut_case_q_0 % 1 == 0:  #48 (line in Coconut source)
                return (1 + 0j, 1j, -1 + 0j, -1j)[int(4 * _coconut_case_q_0)]  #48 (line in Coconut source)
        if _coconut.isinstance(root, RootOfUnity):  #49 (line in Coconut source)
            _coconut_case_q_1 = root.fromRootOfUnity  #49 (line in Coconut source)
            return _cmath.exp(2j * _cmath.pi * float(_coconut_case_q_1))  #49 (line in Coconut source)


        raise _coconut.NotImplementedError  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    @_coconut_match_params('1 root', {"root": 'RootOfUnity', "return": 'complex'})  #42 (line in Coconut source)
    def toComplex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)
        """
    toComplex :: Floating a => RootOfUnity -> Complex a
    -- without a rounding error for the fourth roots
    """  #42 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, RootOfUnity):  #48 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is RootOfUnity and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, RootOfUnity, 'RootOfUnity', 1)  #48 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_1[0]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                q = _coconut_match_set_name_q  #48 (line in Coconut source)
                if 4 * q % 1 == 0:  #48 (line in Coconut source)

                    return (1 + 0j, 1j, -1 + 0j, -1j)[int(4 * q)]  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut_match_check_0 = False  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, RootOfUnity):  #49 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is RootOfUnity and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, RootOfUnity, 'RootOfUnity', 1)  #49 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_3[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                q = _coconut_match_set_name_q  #49 (line in Coconut source)

                return _coconut_tail_call_of(_cmath.exp)(2j * _cmath.pi * float(q))  #49 (line in Coconut source)



        if _coconut_match_check_0 is False:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toComplex', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




__all__ = [  #52 (line in Coconut source)
    "RootOfUnity",  #53 (line in Coconut source)
    "toRootOfUnity",  #54 (line in Coconut source)
    "toComplex"]  #55 (line in Coconut source)
