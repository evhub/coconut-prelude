#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1d796805

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Curvature.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Curvature (the diagrams-lib package): how much curves bend.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



import math as _math  #5 (line in Coconut source)

from prelude.Data.Monoid.Inf import PosFinite  #7 (line in Coconut source)
from prelude.Data.Monoid.Inf import PosInf  #7 (line in Coconut source)
from prelude.Data.Monoid.Inf import PosInfinity  #7 (line in Coconut source)
from prelude.Diagrams.Segment import Cubic  #8 (line in Coconut source)
from prelude.Diagrams.Segment import Linear  #8 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #8 (line in Coconut source)
from prelude.Diagrams.Tangent import tangentAtParam  #9 (line in Coconut source)


if TYPE_CHECKING:  #12 (line in Coconut source)
    def _parts(segment: Segment, t: float) -> (_coconut.typing.Tuple[float, float]):  #12 (line in Coconut source)
        """The two numbers whose quotient is the curvature, before the root of the second one."""  #12 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #12 (line in Coconut source)
            if _coconut.isinstance(segment, _coconut.unhandled_data_type(Linear, 1)[0] or Linear) or _coconut.isinstance(segment, _coconut.unhandled_data_type(Cubic, 3)[0] or Cubic):  #12 (line in Coconut source)
                pass  #12 (line in Coconut source)
            else:  #12 (line in Coconut source)
                _coconut.match_must_be_total(segment)  #12 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #15 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #16 (line in Coconut source)
        if _coconut.isinstance(segment, Linear):  #15 (line in Coconut source)
            return (0, 1)  #15 (line in Coconut source)
        if _coconut.isinstance(segment, Cubic):  #16 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(segment))[0]  #16 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(segment))[1]  #16 (line in Coconut source)
            d = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(segment))[2]  #16 (line in Coconut source)
            _coconut_case_segment_0 = segment  #16 (line in Coconut source)
            first = tangentAtParam(_coconut_case_segment_0, t)  #17 (line in Coconut source)
            second = b * (6 * (3 * t - 2)) + c * (6 - 18 * t) + d * (6 * t)  #18 (line in Coconut source)
            return (  #19 (line in Coconut source)
                first.x * second.y - first.y * second.x,  #20 (line in Coconut source)
                (first.x * first.x + first.y * first.y)**3)  #21 (line in Coconut source)


        raise _coconut.NotImplementedError  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    @_coconut_match_params('0 segment, t', {"segment": 'Segment', "t": 'float', "return": '(_coconut.typing.Tuple[float, float])'})  #12 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #12 (line in Coconut source)
        """The two numbers whose quotient is the curvature, before the root of the second one."""  #12 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #12 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #12 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #12 (line in Coconut source)
        if not _coconut_match_check_0:  #15 (line in Coconut source)
            if _coconut_match_args_len == 2:  #15 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #15 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Linear if TYPE_CHECKING or _coconut_type(Linear) is _coconut_type else _coconut_checkable(Linear)):  #15 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #15 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #15 (line in Coconut source)
                        if not _coconut_match_kwargs:  #15 (line in Coconut source)
                            _coconut_match_check_0 = True  #15 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #15 (line in Coconut source)
                        _coconut_match_check_0 = None  #15 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Linear, 'Linear', 1, ())  #15 (line in Coconut source)
            if _coconut_match_check_0:  #15 (line in Coconut source)

                return (0, 1)  #15 (line in Coconut source)

        if not _coconut_match_check_0:  #16 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("segment" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #16 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("segment")  #16 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #16 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Cubic if TYPE_CHECKING or _coconut_type(Cubic) is _coconut_type else _coconut_checkable(Cubic)):  #16 (line in Coconut source)
                    _coconut_match_set_name_segment = _coconut_match_temp_2  #16 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #16 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_3  #16 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #16 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4[0]  #16 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_4[1]  #16 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_4[2]  #16 (line in Coconut source)
                        if not _coconut_match_kwargs:  #16 (line in Coconut source)
                            _coconut_match_check_0 = True  #16 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #16 (line in Coconut source)
                        _coconut_match_check_0 = None  #16 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Cubic, 'Cubic', 3, ())  #16 (line in Coconut source)
            if _coconut_match_check_0:  #16 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #16 (line in Coconut source)
                b = _coconut_match_set_name_b  #16 (line in Coconut source)
                c = _coconut_match_set_name_c  #16 (line in Coconut source)
                d = _coconut_match_set_name_d  #16 (line in Coconut source)
                t = _coconut_match_set_name_t  #16 (line in Coconut source)

                first = tangentAtParam(segment, t)  #17 (line in Coconut source)
                second = b * (6 * (3 * t - 2)) + c * (6 - 18 * t) + d * (6 * t)  #18 (line in Coconut source)
                return (first.x * second.y - first.y * second.x,  #20 (line in Coconut source)
                    (first.x * first.x + first.y * first.y)**3)  #21 (line in Coconut source)



        if not _coconut_match_check_0:  #12 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #12 (line in Coconut source)




@_coconut_tco  #25 (line in Coconut source)
def _quotient(p: float, q: float) -> PosInf[float]:  #25 (line in Coconut source)
    finite = q != 0 and _math.isfinite(p / q)  #26 (line in Coconut source)
    if finite:  #27 (line in Coconut source)
        return _coconut_tail_call_of(PosFinite)(p / q)  #27 (line in Coconut source)
    return _coconut_tail_call_of(PosInfinity)()  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quotient)  #25 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def curvature(segment: Segment, t: float) -> PosInf[float]:  #30 (line in Coconut source)
    """
    curvature :: Segment Closed V2 n -> n -> PosInf n
    -- 1 over the radius of the circle that's closest to the curve there, which
    --  is positive if it bends to the left
    """  #35 (line in Coconut source)
    p, q = _parts(segment, t)  #36 (line in Coconut source)
    return _coconut_tail_call_of(_quotient)(p, _math.sqrt(q))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curvature)  #30 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def squaredCurvature(segment: Segment, t: float) -> PosInf[float]:  #40 (line in Coconut source)
    """
    squaredCurvature :: Segment Closed V2 n -> n -> PosInf n
    """  #43 (line in Coconut source)
    p, q = _parts(segment, t)  #44 (line in Coconut source)
    return _coconut_tail_call_of(_quotient)(p * p, q)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(squaredCurvature)  #40 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def radiusOfCurvature(segment: Segment, t: float) -> PosInf[float]:  #48 (line in Coconut source)
    """
    radiusOfCurvature :: Segment Closed V2 n -> n -> PosInf n
    -- PosInfinity for something straight
    """  #52 (line in Coconut source)
    p, q = _parts(segment, t)  #53 (line in Coconut source)
    return _coconut_tail_call_of(_quotient)(_math.sqrt(q), p)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radiusOfCurvature)  #48 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def squaredRadiusOfCurvature(segment: Segment, t: float) -> PosInf[float]:  #57 (line in Coconut source)
    """
    squaredRadiusOfCurvature :: Segment Closed V2 n -> n -> PosInf n
    """  #60 (line in Coconut source)
    p, q = _parts(segment, t)  #61 (line in Coconut source)
    return _coconut_tail_call_of(_quotient)(q, p * p)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(squaredRadiusOfCurvature)  #57 (line in Coconut source)


__all__ = [  #65 (line in Coconut source)
    "curvature", "radiusOfCurvature", "squaredCurvature", "squaredRadiusOfCurvature"]  #66 (line in Coconut source)
