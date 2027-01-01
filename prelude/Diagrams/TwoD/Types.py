#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb377f036

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Types (the diagrams-lib package): vectors and points in the
plane, from numbers and to them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import math as _math  #8 (line in Coconut source)

from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.instances import noInstance  #10 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #11 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #12 (line in Coconut source)
from prelude.Diagrams.Angle import Angle  #13 (line in Coconut source)
from prelude.Diagrams.Angle import _get_theta  #13 (line in Coconut source)
from prelude.Diagrams.Angle import _theta  #13 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #14 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #14 (line in Coconut source)
from prelude.Linear.Affine import P  #15 (line in Coconut source)
from prelude.Linear.Affine import Point  #15 (line in Coconut source)
from prelude.Linear.V2 import V2  #16 (line in Coconut source)
from prelude.Linear.V2 import _x  #16 (line in Coconut source)
from prelude.Linear.V2 import _xy  #16 (line in Coconut source)
from prelude.Linear.V2 import _y  #16 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    T2 = _coconut.TypeAliasType("T2", 'Transformation')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    T2 = _coconut_type_alias('T2', 'Transformation', _coconut.globals())  #19 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    P2 = _coconut.TypeAliasType("P2", 'Point')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    P2 = _coconut_type_alias('P2', 'Point', _coconut.globals())  #21 (line in Coconut source)



if TYPE_CHECKING:  #24 (line in Coconut source)
    @_coconut.typing.overload  #24 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    def r2(xy: (_coconut.typing.Tuple[float, float])) -> Vector:  #24 (line in Coconut source)
        """
    r2 :: (n, n) -> V2 n
    mkR2 :: n -> n -> V2 n
    -- a vector, from a pair or two numbers
    """  #24 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #24 (line in Coconut source)
            if _coconut.isinstance(xy, _coconut.tuple) and _coconut.len(xy) == 2:  #24 (line in Coconut source)
                pass  #24 (line in Coconut source)
            else:  #24 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(xy, xy if not _coconut.isinstance(xy, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #24 (line in Coconut source)
        if _coconut.isinstance(xy, _coconut.abc.Sequence) and _coconut.len(xy) == 2:  #32 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[float, float]), None)), _coconut.abc.Sequence) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[float, float]), None)), _coconut.list) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[float, float]), None)), _coconut.tuple) or _coconut.sequence_fits(_coconut.typing.cast(_coconut.typing.Tuple[float, float], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #32 (line in Coconut source)
            _coconut_case_x_0 = xy[0]  # pyright: ignore[reportGeneralTypeIssues]  #32 (line in Coconut source)
            _coconut_case_y_0 = xy[1]  # pyright: ignore[reportGeneralTypeIssues]  #32 (line in Coconut source)
            return V2(_coconut_case_x_0, _coconut_case_y_0)  #32 (line in Coconut source)
        raise _coconut.NotImplementedError  #24 (line in Coconut source)
    @_coconut.typing.overload  #24 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    def r2(x: float, y: float) -> Vector:  #24 (line in Coconut source)
        """
    r2 :: (n, n) -> V2 n
    mkR2 :: n -> n -> V2 n
    -- a vector, from a pair or two numbers
    """  #24 (line in Coconut source)

        return V2(x, y)  #33 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def r2(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)
        """
    r2 :: (n, n) -> V2 n
    mkR2 :: n -> n -> V2 n
    -- a vector, from a pair or two numbers
    """  #24 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    @_coconut_match_params(('1 _coconut_match_arg_0', '0 x, y'))  #24 (line in Coconut source)
    def r2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)
        """
    r2 :: (n, n) -> V2 n
    mkR2 :: n -> n -> V2 n
    -- a vector, from a pair or two numbers
    """  #24 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
        if not _coconut_match_check_0:  #32 (line in Coconut source)
            if _coconut_match_args_len == 1:  #32 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #32 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #32 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #32 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_0[1]  #32 (line in Coconut source)
                    if not _coconut_match_kwargs:  #32 (line in Coconut source)
                        _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                x = _coconut_match_set_name_x  #32 (line in Coconut source)
                y = _coconut_match_set_name_y  #32 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #32 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #32 (line in Coconut source)

                return _coconut_tail_call_of(V2)(x, y)  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #33 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #33 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_2  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                x = _coconut_match_set_name_x  #33 (line in Coconut source)
                y = _coconut_match_set_name_y  #33 (line in Coconut source)

                return _coconut_tail_call_of(V2)(x, y)  #33 (line in Coconut source)



        if _coconut_match_check_0 is False:  #24 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def r2', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




mkR2 = r2  #36 (line in Coconut source)


def unr2(v: Vector) -> (_coconut.typing.Tuple[float, float]):  #39 (line in Coconut source)
    """
    unr2 :: V2 n -> (n, n)
    """  #42 (line in Coconut source)
    return (v.x, v.y)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unr2)  #39 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    @_coconut.typing.overload  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def p2(xy: (_coconut.typing.Tuple[float, float])) -> Point:  #46 (line in Coconut source)
        """
    p2 :: (n, n) -> P2 n
    mkP2 :: n -> n -> P2 n
    -- a point, from a pair or two numbers
    """  #46 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #46 (line in Coconut source)
            if _coconut.isinstance(xy, _coconut.tuple) and _coconut.len(xy) == 2:  #46 (line in Coconut source)
                pass  #46 (line in Coconut source)
            else:  #46 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(xy, xy if not _coconut.isinstance(xy, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #46 (line in Coconut source)
        if _coconut.isinstance(xy, _coconut.abc.Sequence) and _coconut.len(xy) == 2:  #54 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[float, float]), None)), _coconut.abc.Sequence) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[float, float]), None)), _coconut.list) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast((_coconut.typing.Tuple[float, float]), None)), _coconut.tuple) or _coconut.sequence_fits(_coconut.typing.cast(_coconut.typing.Tuple[float, float], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #54 (line in Coconut source)
            _coconut_case_x_1 = xy[0]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            _coconut_case_y_1 = xy[1]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            return P(V2(_coconut_case_x_1, _coconut_case_y_1))  #54 (line in Coconut source)
        raise _coconut.NotImplementedError  #46 (line in Coconut source)
    @_coconut.typing.overload  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def p2(x: float, y: float) -> Point:  #46 (line in Coconut source)
        """
    p2 :: (n, n) -> P2 n
    mkP2 :: n -> n -> P2 n
    -- a point, from a pair or two numbers
    """  #46 (line in Coconut source)

        return P(V2(x, y))  #55 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def p2(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        """
    p2 :: (n, n) -> P2 n
    mkP2 :: n -> n -> P2 n
    -- a point, from a pair or two numbers
    """  #46 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params(('1 _coconut_match_arg_0', '0 x, y'))  #46 (line in Coconut source)
    def p2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        """
    p2 :: (n, n) -> P2 n
    mkP2 :: n -> n -> P2 n
    -- a point, from a pair or two numbers
    """  #46 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        if not _coconut_match_check_1:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #54 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #54 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #54 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3[1]  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_1 = True  #54 (line in Coconut source)
            if _coconut_match_check_1:  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)
                y = _coconut_match_set_name_y  #54 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #54 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)

                return _coconut_tail_call_of(P)(V2(x, y))  #54 (line in Coconut source)

        if not _coconut_match_check_1:  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #55 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #55 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #55 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_1 = True  #55 (line in Coconut source)
            if _coconut_match_check_1:  #55 (line in Coconut source)
                x = _coconut_match_set_name_x  #55 (line in Coconut source)
                y = _coconut_match_set_name_y  #55 (line in Coconut source)

                return _coconut_tail_call_of(P)(V2(x, y))  #55 (line in Coconut source)



        if _coconut_match_check_1 is False:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def p2', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




mkP2 = p2  #58 (line in Coconut source)


def unp2(p: Point) -> (_coconut.typing.Tuple[float, float]):  #61 (line in Coconut source)
    """
    unp2 :: P2 n -> (n, n)
    """  #64 (line in Coconut source)
    return (p.unP.x, p.unP.y)  #65 (line in Coconut source)


#: r2Iso :: Iso' (V2 n) (n, n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unp2)  #61 (line in Coconut source)


r2Iso = iso(unr2, r2)  #69 (line in Coconut source)

#: p2Iso :: Iso' (P2 n) (n, n)
p2Iso = iso(unp2, p2)  #72 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _get_r(x: T.Any) -> float:  #75 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        if _coconut.isinstance(x, V2):  #77 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(x))[0]  #77 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(V2)(x))[1]  #77 (line in Coconut source)
            return _math.hypot(_coconut_case_x_2, y)  #77 (line in Coconut source)
        if _coconut.isinstance(x, P):  #78 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(P)(x))[0]  #78 (line in Coconut source)
            return _get_r(v)  #78 (line in Coconut source)
        _coconut_case_item_0 = x  #79 (line in Coconut source)
        if _coconut.bool():  #79 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #79 (line in Coconut source)
            return method(_coconut_case_x_3, "__norm__")()  #79 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #80 (line in Coconut source)
        return noInstance("HasR", _coconut_case_x_4)  #80 (line in Coconut source)


else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'float'})  #75 (line in Coconut source)
    def _get_r(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)

        while True:  #75 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #75 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
            if not _coconut_match_check_2:  #77 (line in Coconut source)
                if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2)):  #77 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, V2, 'V2', 2)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #77 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_7[1]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_2 = True  #77 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #77 (line in Coconut source)
                            _coconut_match_check_2 = None  #77 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, V2, 'V2', 2, ())  #77 (line in Coconut source)
                if _coconut_match_check_2:  #77 (line in Coconut source)
                    x = _coconut_match_set_name_x  #77 (line in Coconut source)
                    y = _coconut_match_set_name_y  #77 (line in Coconut source)

                    return _coconut_tail_call_of(_math.hypot)(x, y)  #77 (line in Coconut source)

            if not _coconut_match_check_2:  #78 (line in Coconut source)
                if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)):  #78 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, P, 'P', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #78 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_9[0]  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_2 = True  #78 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #78 (line in Coconut source)
                            _coconut_match_check_2 = None  #78 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, P, 'P', 1, ())  #78 (line in Coconut source)
                if _coconut_match_check_2:  #78 (line in Coconut source)
                    v = _coconut_match_set_name_v  #78 (line in Coconut source)

                    try:  #78 (line in Coconut source)
                        _coconut_tre_check_0 = _get_r is _coconut_recursive_func_0  #78 (line in Coconut source)
                    except _coconut.NameError:  #78 (line in Coconut source)
                        _coconut_tre_check_0 = False  #78 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #78 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (v,), {}  #78 (line in Coconut source)
                        continue  #78 (line in Coconut source)
                    else:  #78 (line in Coconut source)
                        return _coconut_tail_call_of(_get_r)(v)  #78 (line in Coconut source)


            if not _coconut_match_check_2:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                    if (defines)(_coconut_match_temp_10, "__norm__"):  #79 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_2 = True  #79 (line in Coconut source)
                if _coconut_match_check_2:  #79 (line in Coconut source)
                    x = _coconut_match_set_name_x  #79 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__norm__"))()  #79 (line in Coconut source)

            if not _coconut_match_check_2:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #80 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_2 = True  #80 (line in Coconut source)
                if _coconut_match_check_2:  #80 (line in Coconut source)
                    x = _coconut_match_set_name_x  #80 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("HasR", x)  #80 (line in Coconut source)



            if not _coconut_match_check_2:  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _get_r', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #75 (line in Coconut source)
            return None  #75 (line in Coconut source)

    _coconut_recursive_func_0 = _get_r  #75 (line in Coconut source)



if TYPE_CHECKING:  #83 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _set_r(x: _coconut_typevar_A_0, r: float) -> _coconut_typevar_A_0:  #83 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        if _coconut.isinstance(x, V2) and _coconut.bool():  #85 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(x))[0]  #85 (line in Coconut source)
            assert _coconut_case_item_1 == 0  #85 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(x))[1]  #85 (line in Coconut source)
            assert _coconut_case_item_2 == 0  #85 (line in Coconut source)
            return T.cast(T.Any, V2(r, 0))  #85 (line in Coconut source)
        if _coconut.isinstance(x, V2):  #86 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(x))[0]  #86 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(V2)(x))[1]  #86 (line in Coconut source)
            s = r / _math.hypot(_coconut_case_x_5, y)  #87 (line in Coconut source)
            return T.cast(T.Any, V2(s * _coconut_case_x_5, s * y))  #88 (line in Coconut source)
        if _coconut.isinstance(x, P):  #89 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(P)(x))[0]  #89 (line in Coconut source)
            return T.cast(T.Any, P(_set_r(v, r)))  #89 (line in Coconut source)
        return noInstance("HasR", x)  #90 (line in Coconut source)


#: _r :: (HasR t, RealFloat n) => Lens' (t n) n
#: -- how long a vector is, or how far a point is from the origin
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('0 x, r', {"r": 'float'})  #83 (line in Coconut source)
    def _set_r(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
        if not TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_sentinel  #83 (line in Coconut source)
        if not _coconut_match_check_3:  #85 (line in Coconut source)
            if not TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2))) if 1 <= _coconut_match_args_len <= 2 else False  #85 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #85 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #85 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2))):  #85 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_13, V2, 'V2', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_14  #85 (line in Coconut source)
                        if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_12[0] == 0) and (_coconut_match_temp_12[1] == 0):  #85 (line in Coconut source)
                            if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                _coconut_match_check_3 = True  #85 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #85 (line in Coconut source)
                            _coconut_match_check_3 = None  #85 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_13, V2, 'V2', 2, ())  #85 (line in Coconut source)
                if _coconut_match_check_3:  #85 (line in Coconut source)
                    r = _coconut_match_set_name_r  #85 (line in Coconut source)

                    return T.cast(T.Any, V2(r, 0))  #85 (line in Coconut source)

        if not _coconut_match_check_3:  #86 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #86 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #86 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2))):  #86 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, V2, 'V2', 2) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_match_temp_15 else _coconut_match_temp_15  # type: _coconut_matched_fields  #86 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_16  #86 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #86 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #86 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_17[1]  #86 (line in Coconut source)
                            if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                _coconut_match_check_3 = True  #86 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #86 (line in Coconut source)
                            _coconut_match_check_3 = None  #86 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_15, V2, 'V2', 2, ())  #86 (line in Coconut source)
                if _coconut_match_check_3:  #86 (line in Coconut source)
                    x = _coconut_match_set_name_x  #86 (line in Coconut source)
                    y = _coconut_match_set_name_y  #86 (line in Coconut source)
                    r = _coconut_match_set_name_r  #86 (line in Coconut source)

                    s = r / _math.hypot(x, y)  #87 (line in Coconut source)
                    return T.cast(T.Any, V2(s * x, s * y))  #88 (line in Coconut source)

        if not _coconut_match_check_3:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)):  #89 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, P, 'P', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_19  #89 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_20[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_3 = True  #89 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #89 (line in Coconut source)
                        _coconut_match_check_3 = None  #89 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, P, 'P', 1, ())  #89 (line in Coconut source)
            if _coconut_match_check_3:  #89 (line in Coconut source)
                v = _coconut_match_set_name_v  #89 (line in Coconut source)
                r = _coconut_match_set_name_r  #89 (line in Coconut source)

                return T.cast(T.Any, P(_set_r(v, r)))  #89 (line in Coconut source)

        if not _coconut_match_check_3:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_3 = True  #90 (line in Coconut source)
            if _coconut_match_check_3:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasR", x)  #90 (line in Coconut source)





        if not _coconut_match_check_3:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set_r[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #83 (line in Coconut source)




_r = lens(_get_r, _set_r)  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def mkPolar(r: float, a: Angle) -> Vector:  #98 (line in Coconut source)
    """
    mkPolar :: n -> Angle n -> V2 n
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(V2)(r * _math.cos(a.radians), r * _math.sin(a.radians))  #102 (line in Coconut source)


#: r2PolarIso :: Iso' (V2 n) (n, Angle n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkPolar)  #98 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(mkPolar(r, a)) for [r, a] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #106 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #106 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #106 (line in Coconut source)
            r = _coconut.unmatched  #106 (line in Coconut source)
            a = _coconut.unmatched  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, a))', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_args[0]  #106 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, a))', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_match_temp_21[0]  #106 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_match_temp_21[1]  #106 (line in Coconut source)
        if _coconut_match_kwargs:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, a))', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)
        r = _coconut_match_set_name_r  #106 (line in Coconut source)
        a = _coconut_match_set_name_a  #106 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #106 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, a))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)
        return _coconut_tail_call_of(mkPolar)(r, a)  #106 (line in Coconut source)

r2PolarIso = iso(lambda v: (_get_r(v), _get_theta(v)), ((lambda _coconut_lambda_arg_0: ([(mkPolar(r, a)) for [r, a] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #106 (line in Coconut source)


__all__ = [  #109 (line in Coconut source)
    "V2",  #110 (line in Coconut source)
    "T2",  #111 (line in Coconut source)
    "P2",  #112 (line in Coconut source)
    "r2",  #113 (line in Coconut source)
    "mkR2",  #114 (line in Coconut source)
    "unr2",  #115 (line in Coconut source)
    "p2",  #116 (line in Coconut source)
    "mkP2",  #117 (line in Coconut source)
    "unp2",  #118 (line in Coconut source)
    "r2Iso",  #119 (line in Coconut source)
    "p2Iso",  #120 (line in Coconut source)
    "_x",  #121 (line in Coconut source)
    "_y",  #122 (line in Coconut source)
    "_xy",  #123 (line in Coconut source)
    "_r",  #124 (line in Coconut source)
    "_theta",  #125 (line in Coconut source)
    "mkPolar",  #126 (line in Coconut source)
    "r2PolarIso"]  #127 (line in Coconut source)
