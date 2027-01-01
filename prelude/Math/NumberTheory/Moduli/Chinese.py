#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x36a76b23

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Moduli/Chinese.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Moduli.Chinese (from arithmoi): the Chinese remainder theorem.

    chineseSomeMod(Mod(3, 4), Mod(5, 6))        # Just (11 `modulo` 12)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



from fractions import Fraction as _Fraction  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.Data.Euclidean import gcdExt  #10 (line in Coconut source)
from prelude.Data.Euclidean import quot  #10 (line in Coconut source)
from prelude.Data.Euclidean import rem  #10 (line in Coconut source)
from prelude.Data.Mod import Mod  #11 (line in Coconut source)
from prelude.Data.Semiring import isZero  #12 (line in Coconut source)
from prelude.Data.Semiring import one  #12 (line in Coconut source)
from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)

@_coconut_tco  #22 (line in Coconut source)
def chinese(x: (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0]), y: (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]:  #17 (line in Coconut source)
    """
    chinese :: (Eq a, Ring a, Euclidean a) => (a, a) -> (a, a) -> Maybe (a, a)
    -- chinese((n1, m1), (n2, m2)) is an n and m, such that numbers are n by the modulus m just if
    --  they're n1 by m1 and n2 by m2, or Nothing if no number is both. (n can be negative.)
    """  #22 (line in Coconut source)
    n1: T.Any = x[0]  #23 (line in Coconut source)
    m1: T.Any = x[1]  #24 (line in Coconut source)
    n2: T.Any = y[0]  #25 (line in Coconut source)
    m2: T.Any = y[1]  #26 (line in Coconut source)
    d, u = gcdExt(m1, m2)  #27 (line in Coconut source)
    v = quot(d - m1 * u, m2)  #28 (line in Coconut source)
    if not isZero(rem(n1 - n2, d)):  #29 (line in Coconut source)
        return nothing  #30 (line in Coconut source)
    m = m1 * m2 if d == (asTypeOf)(one, d) else quot(m1, d) * m2  #31 (line in Coconut source)
    return _coconut_tail_call_of(Just)((rem(v * quot(m2, d) * n1 + u * quot(m1, d) * n2, m), m))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chinese)  #17 (line in Coconut source)


def _fits(x: Mod, r: _coconut.typing.Union[int, _Fraction]) -> bool:  #35 (line in Coconut source)
    """Whether a rational number is x by its modulus."""  #36 (line in Coconut source)
    try:  #37 (line in Coconut source)
        return x * 0 + r == x  #38 (line in Coconut source)
    except ZeroDivisionError:  #39 (line in Coconut source)
        return False  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits)  #35 (line in Coconut source)


if TYPE_CHECKING:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def chineseSomeMod(x: _coconut.typing.Union[Mod, int, _Fraction], y: _coconut.typing.Union[Mod, int, _Fraction]) -> Maybe[T.Any]:  #43 (line in Coconut source)
        """
    chineseSomeMod :: SomeMod -> SomeMod -> Maybe SomeMod
    -- what's known about a number that's both of these; an ordinary number can be one of them
    """  #43 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Mod, 'Mod', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        if _coconut.isinstance(x, Mod) and _coconut.isinstance(y, Mod):  #49 (line in Coconut source)
            n1 = _coconut.data_fields_tuple(_coconut.fields_of(Mod)(x))[0]  #49 (line in Coconut source)
            m1 = _coconut.data_fields_tuple(_coconut.fields_of(Mod)(x))[1]  #49 (line in Coconut source)
            n2 = _coconut.data_fields_tuple(_coconut.fields_of(Mod)(y))[0]  #49 (line in Coconut source)
            m2 = _coconut.data_fields_tuple(_coconut.fields_of(Mod)(y))[1]  #49 (line in Coconut source)
            _coconut_case_match_to_0 = chinese((n1, m1), (n2, m2))  #50 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #51 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #51 (line in Coconut source)
                n = _coconut.unmatched  #51 (line in Coconut source)
                m = _coconut.unmatched  #51 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #51 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #51 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0[0]  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #51 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_1[1]  #51 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_case_match_check_0:  #51 (line in Coconut source)
                n = _coconut_match_set_name_n  #51 (line in Coconut source)
                m = _coconut_match_set_name_m  #51 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #51 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((n, m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #51 (line in Coconut source)
                return Just(Mod(n, abs(m)))  #52 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #53 (line in Coconut source)
                return nothing  #54 (line in Coconut source)

            return None  #49 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Mod, _coconut.typing.cast(Mod, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #55 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  # type: ignore  #55 (line in Coconut source)
            _coconut_case_r_0 = _coconut_sentinel  # type: ignore  #55 (line in Coconut source)
            _coconut_case_x_0 = x  # type: ignore  #55 (line in Coconut source)
            return Just(_coconut_case_r_0) if _fits(_coconut_case_x_0, _coconut_case_r_0) else nothing  # type: ignore  #55 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Mod, _coconut.typing.cast(Mod, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #56 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_1):  # type: ignore  #56 (line in Coconut source)
            _coconut_case_y_0 = y  # type: ignore  #56 (line in Coconut source)
            _coconut_case_r_1 = x  # type: ignore  #56 (line in Coconut source)
            return Just(_coconut_case_r_1) if _fits(_coconut_case_y_0, _coconut_case_r_1) else nothing  # type: ignore  #56 (line in Coconut source)
        r1 = x  #57 (line in Coconut source)
        r2 = y  #57 (line in Coconut source)
        return Just(r1) if r1 == r2 else nothing  #57 (line in Coconut source)


else:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": '_coconut.typing.Union[Mod, int, _Fraction]', "y": '_coconut.typing.Union[Mod, int, _Fraction]', "return": 'Maybe[T.Any]'})  #43 (line in Coconut source)
    def chineseSomeMod(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    chineseSomeMod :: SomeMod -> SomeMod -> Maybe SomeMod
    -- what's known about a number that's both of these; an ordinary number can be one of them
    """  #43 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #43 (line in Coconut source)
        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 2:  #49 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #49 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #49 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_2, Mod if TYPE_CHECKING or _coconut_type(Mod) is _coconut_type else _coconut_checkable(Mod))) and (_coconut.isinstance(_coconut_match_temp_3, Mod if TYPE_CHECKING or _coconut_type(Mod) is _coconut_type else _coconut_checkable(Mod))):  #49 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, Mod, 'Mod', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Mod, 'Mod', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_5 is not None):  #49 (line in Coconut source)
                        _coconut_match_set_name_n1 = _coconut_match_temp_4[0]  #49 (line in Coconut source)
                        _coconut_match_set_name_m1 = _coconut_match_temp_4[1]  #49 (line in Coconut source)
                        _coconut_match_set_name_n2 = _coconut_match_temp_5[0]  #49 (line in Coconut source)
                        _coconut_match_set_name_m2 = _coconut_match_temp_5[1]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #49 (line in Coconut source)
                        _coconut_match_check_0 = None  #49 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Mod, 'Mod', 2, ())  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                n1 = _coconut_match_set_name_n1  #49 (line in Coconut source)
                m1 = _coconut_match_set_name_m1  #49 (line in Coconut source)
                n2 = _coconut_match_set_name_n2  #49 (line in Coconut source)
                m2 = _coconut_match_set_name_m2  #49 (line in Coconut source)

                _coconut_case_match_to_0 = chinese((n1, m1), (n2, m2))  #50 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut.unmatched  #51 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut.unmatched  #51 (line in Coconut source)
                    n = _coconut.unmatched  #51 (line in Coconut source)
                    m = _coconut.unmatched  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #51 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #51 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0[0]  #51 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #51 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_1[0]  #51 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_1[1]  #51 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_case_match_check_0:  #51 (line in Coconut source)
                    n = _coconut_match_set_name_n  #51 (line in Coconut source)
                    m = _coconut_match_set_name_m  #51 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #51 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((n, m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #51 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(Mod(n, abs(m)))  #52 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #53 (line in Coconut source)
                    return nothing  #54 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  # type: ignore  #55 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #55 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  # type: ignore  #55 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, Mod):  # type: ignore  #55 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  # type: ignore  #55 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_7  # type: ignore  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #55 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #55 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #55 (line in Coconut source)
                r = _coconut_match_set_name_r  # type: ignore  #55 (line in Coconut source)

                if _fits(x, r):  # type: ignore  #55 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(r)  # type: ignore  #55 (line in Coconut source)
                return nothing  # type: ignore  #55 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #56 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  # type: ignore  #56 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #56 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_8  # type: ignore  #56 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, Mod):  # type: ignore  #56 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_9  # type: ignore  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #56 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #56 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #56 (line in Coconut source)
                r = _coconut_match_set_name_r  # type: ignore  #56 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #56 (line in Coconut source)

                if _fits(y, r):  # type: ignore  #56 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(r)  # type: ignore  #56 (line in Coconut source)
                return nothing  # type: ignore  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("r1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("r2" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r1")  #57 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r2")  #57 (line in Coconut source)
                _coconut_match_set_name_r1 = _coconut_match_temp_10  #57 (line in Coconut source)
                _coconut_match_set_name_r2 = _coconut_match_temp_11  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                r1 = _coconut_match_set_name_r1  #57 (line in Coconut source)
                r2 = _coconut_match_set_name_r2  #57 (line in Coconut source)

                if r1 == r2:  #57 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(r1)  #57 (line in Coconut source)
                return nothing  #57 (line in Coconut source)



        if not _coconut_match_check_0:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def chineseSomeMod', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #43 (line in Coconut source)




__all__ = [  #60 (line in Coconut source)
    "chinese",  #61 (line in Coconut source)
    "chineseSomeMod"]  #62 (line in Coconut source)
