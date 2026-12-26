#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x300842a8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Moduli/Cbrt.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Moduli.Cbrt (from arithmoi): the cubic residue symbol of EisensteinIntegers.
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



from prelude.Data.Euclidean import quot  #5 (line in Coconut source)
from prelude.Data.Euclidean import rem  #5 (line in Coconut source)
from prelude.Math.NumberTheory.Quadratic.EisensteinIntegers import EisensteinInteger  #6 (line in Coconut source)
from prelude.Math.NumberTheory.Quadratic.EisensteinIntegers import ω  #6 (line in Coconut source)
from prelude.base.types import error  #7 (line in Coconut source)


class _coconut_union_CubicSymbol(_coconut.union_base):  #10 (line in Coconut source)
    """
    data CubicSymbol = Zero | Omega | OmegaSquare | One
    -- a Semigroup, which multiplies them; they're shown as 0, ω, ω², and 1
    """  #14 (line in Coconut source)
    __slots__ = ()  #10 (line in Coconut source)
    if TYPE_CHECKING:  #10 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Zero], _coconut.typing.Type[Omega], _coconut.typing.Type[OmegaSquare], _coconut.typing.Type[One]], ...]]'  #10 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CubicSymbol]]'  #10 (line in Coconut source)
    else:  #10 (line in Coconut source)
        _coconut_union_variants = ('Zero', 'Omega', 'OmegaSquare', 'One')  #10 (line in Coconut source)

    if TYPE_CHECKING:  #24 (line in Coconut source)
        @_coconut_tco  #24 (line in Coconut source)
        def __mappend__(self: CubicSymbol, other: CubicSymbol) -> CubicSymbol:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)

            if _coconut.isinstance(self, Zero):  #26 (line in Coconut source)
                return Zero()  #26 (line in Coconut source)
            if _coconut.isinstance(other, Zero):  #27 (line in Coconut source)
                return Zero()  #27 (line in Coconut source)
            x = self  #28 (line in Coconut source)
            y = other  #28 (line in Coconut source)
            return _power(_exponent(x) + _exponent(y))  #28 (line in Coconut source)

    else:  #24 (line in Coconut source)
        @_coconut_tco  #24 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'CubicSymbol', "return": 'CubicSymbol'}, classdict=_coconut.locals())  #24 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #26 (line in Coconut source)
                if _coconut_match_args_len == 2:  #26 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Zero):  #26 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Zero and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Zero, 'Zero', 0)  #26 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)

                    return Zero()  #26 (line in Coconut source)

            if not _coconut_match_check_0:  #27 (line in Coconut source)
                if _coconut_match_args_len == 2:  #27 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Zero):  #27 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Zero and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Zero, 'Zero', 0)  #27 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)

                    return Zero()  #27 (line in Coconut source)

            if not _coconut_match_check_0:  #28 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #28 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #28 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #28 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)
                    x = _coconut_match_set_name_x  #28 (line in Coconut source)
                    y = _coconut_match_set_name_y  #28 (line in Coconut source)

                    return _coconut_tail_call_of(_power)(_exponent(x) + _exponent(y))  #28 (line in Coconut source)


            if _coconut_match_check_0 is False:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




    if TYPE_CHECKING:  #30 (line in Coconut source)
        @_coconut_tco  #30 (line in Coconut source)
        def __stimes__(self: CubicSymbol, n: int) -> CubicSymbol:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)

            if _coconut.isinstance(self, Zero):  #32 (line in Coconut source)
                return Zero() if n % 3 else One()  #32 (line in Coconut source)
            x = self  #33 (line in Coconut source)
            return _power(_exponent(x) * n)  #33 (line in Coconut source)

    else:  #30 (line in Coconut source)
        @_coconut_tco  #30 (line in Coconut source)
        @_coconut_match_params('1 self, n', {"n": 'int', "return": 'CubicSymbol'}, classdict=_coconut.locals())  #30 (line in Coconut source)
        def __stimes__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #30 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #30 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #30 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #30 (line in Coconut source)
            if not _coconut_match_check_1:  #32 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #32 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #32 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Zero):  #32 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Zero and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Zero, 'Zero', 0)  #32 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_7  #32 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #32 (line in Coconut source)
                            if not _coconut_match_kwargs:  #32 (line in Coconut source)
                                _coconut_match_check_1 = True  #32 (line in Coconut source)
                if _coconut_match_check_1:  #32 (line in Coconut source)
                    n = _coconut_match_set_name_n  #32 (line in Coconut source)

                    return Zero() if n % 3 else One()  #32 (line in Coconut source)

            if not _coconut_match_check_1:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #33 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #33 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_10  #33 (line in Coconut source)
                    if not _coconut_match_kwargs:  #33 (line in Coconut source)
                        _coconut_match_check_1 = True  #33 (line in Coconut source)
                if _coconut_match_check_1:  #33 (line in Coconut source)
                    x = _coconut_match_set_name_x  #33 (line in Coconut source)
                    n = _coconut_match_set_name_n  #33 (line in Coconut source)

                    return _coconut_tail_call_of(_power)(_exponent(x) * n)  #33 (line in Coconut source)


            if _coconut_match_check_1 is False:  #30 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __stimes__', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)




    @staticmethod  #35 (line in Coconut source)
    def __mempty__() -> CubicSymbol:  #36 (line in Coconut source)
        return One()  #36 (line in Coconut source)


    if TYPE_CHECKING:  #38 (line in Coconut source)
        def __show__(self: CubicSymbol) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #38 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #38 (line in Coconut source)
                if _coconut.isinstance(self, Zero) or _coconut.isinstance(self, Omega) or _coconut.isinstance(self, OmegaSquare) or _coconut.isinstance(self, One):  #38 (line in Coconut source)
                    pass  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #38 (line in Coconut source)
            if _coconut.isinstance(self, Zero):  #40 (line in Coconut source)
                return "0"  #40 (line in Coconut source)
            if _coconut.isinstance(self, Omega):  #41 (line in Coconut source)
                return "ω"  #41 (line in Coconut source)
            if _coconut.isinstance(self, OmegaSquare):  #42 (line in Coconut source)
                return "ω²"  #42 (line in Coconut source)
            if _coconut.isinstance(self, One):  #43 (line in Coconut source)
                return "1"  #43 (line in Coconut source)


            raise _coconut.NotImplementedError  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #38 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #38 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #38 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #38 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
            if not _coconut_match_check_2:  #40 (line in Coconut source)
                if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Zero):  #40 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Zero and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, Zero, 'Zero', 0)  #40 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                _coconut_match_check_2 = True  #40 (line in Coconut source)
                if _coconut_match_check_2:  #40 (line in Coconut source)

                    return "0"  #40 (line in Coconut source)

            if not _coconut_match_check_2:  #41 (line in Coconut source)
                if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #41 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Omega):  #41 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Omega and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, Omega, 'Omega', 0)  #41 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_2 = True  #41 (line in Coconut source)
                if _coconut_match_check_2:  #41 (line in Coconut source)

                    return "ω"  #41 (line in Coconut source)

            if not _coconut_match_check_2:  #42 (line in Coconut source)
                if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #42 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, OmegaSquare):  #42 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is OmegaSquare and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, OmegaSquare, 'OmegaSquare', 0)  #42 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_2 = True  #42 (line in Coconut source)
                if _coconut_match_check_2:  #42 (line in Coconut source)

                    return "ω²"  #42 (line in Coconut source)

            if not _coconut_match_check_2:  #43 (line in Coconut source)
                if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, One):  #43 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is One and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, One, 'One', 0)  #43 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_2 = True  #43 (line in Coconut source)
                if _coconut_match_check_2:  #43 (line in Coconut source)

                    return "1"  #43 (line in Coconut source)



            if _coconut_match_check_2 is False:  #38 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #10 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CubicSymbol = _coconut.class_named(_coconut_py_str('CubicSymbol'))(_coconut_union_CubicSymbol)  #10 (line in Coconut source)
class Zero(_coconut_union_CubicSymbol, _coconut.collections.namedtuple("Zero", ()), _coconut.union_variant):  #15 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ()  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)


class Omega(_coconut_union_CubicSymbol, _coconut.collections.namedtuple("Omega", ()), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ()  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)


class OmegaSquare(_coconut_union_CubicSymbol, _coconut.collections.namedtuple("OmegaSquare", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)


class One(_coconut_union_CubicSymbol, _coconut.collections.namedtuple("One", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)


if TYPE_CHECKING:  #10 (line in Coconut source)
    CubicSymbol = Zero | Omega | OmegaSquare | One  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    _coconut_union_CubicSymbol.__union_variants__ = (Zero, Omega, OmegaSquare, One)  #10 (line in Coconut source)
    _coconut_union_CubicSymbol.__union__ = _coconut_union_CubicSymbol  #10 (line in Coconut source)
    CubicSymbol = _coconut_union_CubicSymbol  #10 (line in Coconut source)

def _power(k: int) -> CubicSymbol:  #46 (line in Coconut source)
    return (One(), Omega(), OmegaSquare())[k % 3]  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_power)  #46 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    def _exponent(symbol: CubicSymbol) -> int:  #50 (line in Coconut source)

        if _coconut.isinstance(symbol, Omega):  #52 (line in Coconut source)
            return 1  #52 (line in Coconut source)
        if _coconut.isinstance(symbol, OmegaSquare):  #53 (line in Coconut source)
            return 2  #53 (line in Coconut source)
        return 0  #54 (line in Coconut source)


else:  #50 (line in Coconut source)
    @_coconut_match_params('1 symbol', {"symbol": 'CubicSymbol', "return": 'int'})  #50 (line in Coconut source)
    def _exponent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        if not _coconut_match_check_3:  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Omega):  #52 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Omega and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, Omega, 'Omega', 0)  #52 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_3 = True  #52 (line in Coconut source)
            if _coconut_match_check_3:  #52 (line in Coconut source)

                return 1  #52 (line in Coconut source)

        if not _coconut_match_check_3:  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, OmegaSquare):  #53 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is OmegaSquare and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, OmegaSquare, 'OmegaSquare', 0)  #53 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_3 = True  #53 (line in Coconut source)
            if _coconut_match_check_3:  #53 (line in Coconut source)

                return 2  #53 (line in Coconut source)

        if not _coconut_match_check_3:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_3 = True  #54 (line in Coconut source)
            if _coconut_match_check_3:  #54 (line in Coconut source)

                return 0  #54 (line in Coconut source)



        if _coconut_match_check_3 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exponent', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




if TYPE_CHECKING:  #57 (line in Coconut source)
    def symbolToNum(symbol: CubicSymbol) -> EisensteinInteger:  #57 (line in Coconut source)
        """
    symbolToNum :: CubicSymbol -> EisensteinInteger
    """  #57 (line in Coconut source)

        if _coconut.isinstance(symbol, Zero):  #62 (line in Coconut source)
            return 0 * ω  #62 (line in Coconut source)
        return ω**_exponent(symbol)  #63 (line in Coconut source)


else:  #57 (line in Coconut source)
    @_coconut_match_params('0 symbol', {"symbol": 'CubicSymbol', "return": 'EisensteinInteger'})  #57 (line in Coconut source)
    def symbolToNum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """
    symbolToNum :: CubicSymbol -> EisensteinInteger
    """  #57 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        if not _coconut_match_check_4:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Zero):  #62 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Zero and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, Zero, 'Zero', 0)  #62 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_4 = True  #62 (line in Coconut source)
            if _coconut_match_check_4:  #62 (line in Coconut source)

                return 0 * ω  #62 (line in Coconut source)

        if not _coconut_match_check_4:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("symbol" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("symbol")  #63 (line in Coconut source)
                _coconut_match_set_name_symbol = _coconut_match_temp_25  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_4 = True  #63 (line in Coconut source)
            if _coconut_match_check_4:  #63 (line in Coconut source)
                symbol = _coconut_match_set_name_symbol  #63 (line in Coconut source)

                return ω**_exponent(symbol)  #63 (line in Coconut source)



        if _coconut_match_check_4 is False:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def symbolToNum', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




@_coconut_tco  #66 (line in Coconut source)
def cubicSymbol(alpha: EisensteinInteger, beta: EisensteinInteger) -> CubicSymbol:  #66 (line in Coconut source)
    """
    cubicSymbol :: EisensteinInteger -> EisensteinInteger -> CubicSymbol
    -- for a prime beta, whether alpha is a cube by that modulus (One), or a multiple of it (Zero);
    --  beta can't have a factor in common with 3
    """  #71 (line in Coconut source)
    if not rem(beta, 1 - ω):  #72 (line in Coconut source)
        return _coconut_tail_call_of(error)("Math.NumberTheory.Moduli.Cbrt: denominator is not coprime to 3.")  #73 (line in Coconut source)
    return _coconut_tail_call_of(_symbol)(alpha, beta, 0)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cubicSymbol)  #66 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _symbol(  #77 (line in Coconut source)
    alpha: EisensteinInteger,  #78 (line in Coconut source)
    beta: EisensteinInteger,  #79 (line in Coconut source)
    exponent: int  #80 (line in Coconut source)
    ) -> CubicSymbol:  #81 (line in Coconut source)
    """The symbol times ω ** exponent, by cubic reciprocity, much as gcd goes."""  #82 (line in Coconut source)
    while True:  #77 (line in Coconut source)
        _, delta = _primary(beta)  #83 (line in Coconut source)
        j, rest = _split_off(1 - ω, rem(alpha, beta))  #84 (line in Coconut source)
        i, gamma = _primary(rest) if rest else (0, rest)  #85 (line in Coconut source)
        m, n = quot(delta - 1, 3 + 0 * ω)  #86 (line in Coconut source)
        power = exponent + j * m - (m + n) * i  #87 (line in Coconut source)
        if delta == 1:  #88 (line in Coconut source)
            return _coconut_tail_call_of(_power)(power)  #89 (line in Coconut source)
        if gamma == 0:  #90 (line in Coconut source)
            return Zero()  #91 (line in Coconut source)
        if gamma == 1:  #92 (line in Coconut source)
            return _coconut_tail_call_of(_power)(power)  #92 (line in Coconut source)
        try:  #92 (line in Coconut source)
            _coconut_tre_check_0 = _symbol is _coconut_recursive_func_0  #92 (line in Coconut source)
        except _coconut.NameError:  #92 (line in Coconut source)
            _coconut_tre_check_0 = False  #92 (line in Coconut source)
        if _coconut_tre_check_0:  #92 (line in Coconut source)
            (alpha, beta, exponent,) = (delta, gamma, power,)  #92 (line in Coconut source)
            continue  #92 (line in Coconut source)
        else:  #92 (line in Coconut source)
            return _coconut_tail_call_of(_symbol)(delta, gamma, power)  #92 (line in Coconut source)
        return None  #77 (line in Coconut source)


_coconut_recursive_func_0 = _symbol  #77 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbol)  #77 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _split_off(  #95 (line in Coconut source)
    p: EisensteinInteger,  #96 (line in Coconut source)
    x: EisensteinInteger,  #97 (line in Coconut source)
    k: int=0) -> (  #98 (line in Coconut source)
    _coconut.typing.Tuple[int, EisensteinInteger]):  #99 (line in Coconut source)
    """How many times p divides x (more than k), and what's left of it."""  #100 (line in Coconut source)
    while True:  #95 (line in Coconut source)
        if x == 0:  #101 (line in Coconut source)
            return 0, x  #102 (line in Coconut source)
        q, r = x.__quotRem__(p)  #103 (line in Coconut source)
        if r:  #104 (line in Coconut source)
            return (k, x)  #104 (line in Coconut source)
        try:  #104 (line in Coconut source)
            _coconut_tre_check_0 = _split_off is _coconut_recursive_func_1  #104 (line in Coconut source)
        except _coconut.NameError:  #104 (line in Coconut source)
            _coconut_tre_check_0 = False  #104 (line in Coconut source)
        if _coconut_tre_check_0:  #104 (line in Coconut source)
            (p, x, k,) = (p, q, k + 1,)  #104 (line in Coconut source)
            continue  #104 (line in Coconut source)
        else:  #104 (line in Coconut source)
            return _coconut_tail_call_of(_split_off)(p, q, k + 1)  #104 (line in Coconut source)
        return None  #95 (line in Coconut source)


_coconut_recursive_func_1 = _split_off  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_off)  #95 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _primary(x: EisensteinInteger) -> (_coconut.typing.Tuple[int, EisensteinInteger]):  #107 (line in Coconut source)
    """x as a power of ω times something that's 1 or -1 by the modulus 3, with the sign of 1."""  #108 (line in Coconut source)
    found = (  #109 (line in Coconut source)
        (k, y * sign)  #110 (line in Coconut source)
        for k in range(3)  #111 (line in Coconut source)
        for sign in (1, -1)  #112 (line in Coconut source)
        for y in [x * ω**(-k % 3),]  #113 (line in Coconut source)
        if rem(y * sign - 1, 3 + 0 * ω) == 0)  #114 (line in Coconut source)
    answer = next(found, None)  #116 (line in Coconut source)
    if answer is not None:  #117 (line in Coconut source)
        return answer  #117 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #117 (line in Coconut source)
        "Math.NumberTheory.Moduli.Cbrt: primary decomposition failed.")  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_primary)  #107 (line in Coconut source)


__all__ = [  #122 (line in Coconut source)
    "CubicSymbol",  #123 (line in Coconut source)
    "Zero",  #124 (line in Coconut source)
    "Omega",  #125 (line in Coconut source)
    "OmegaSquare",  #126 (line in Coconut source)
    "One",  #127 (line in Coconut source)
    "symbolToNum",  #128 (line in Coconut source)
    "cubicSymbol"]  #129 (line in Coconut source)
