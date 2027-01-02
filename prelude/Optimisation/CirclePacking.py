#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x249b2db9

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Optimisation/CirclePacking.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Optimisation.CirclePacking (the circle-packing package): puts circles next to
each other, so that they take little room together.

    packCircles(ident, [1, 2, 3])   # [(3, (x, y)), (2, …), (1, …)]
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
import math as _math  #9 (line in Coconut source)

from prelude.base.types import error  #11 (line in Coconut source)


_eps = 0.00001  #14 (line in Coconut source)


class _Circle(_coconut.NamedTuple("_Circle", [("radius", 'float'), ("x", 'float'), ("y", 'float'), ("of", 'T.Any')])):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('radius', 'x', 'y', 'of')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        radius: float  #17 (line in Coconut source)
        x: float  #17 (line in Coconut source)
        y: float  #17 (line in Coconut source)
        of: T.Any  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius, x, y, of,) = _coconut.data_field_getters(4)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius', 'x', 'y', 'of'))  #17 (line in Coconut source)


def _middle(placed: _coconut.typing.Sequence[_Circle]) -> (_coconut.typing.Tuple[float, float]):  #20 (line in Coconut source)
    """Where circles are on average, with each counting for its area."""  #21 (line in Coconut source)
    area = sum((c.radius**2 for c in placed))  #22 (line in Coconut source)
    return (  #23 (line in Coconut source)
        sum((c.x * c.radius**2 for c in placed)) / area,  #24 (line in Coconut source)
        sum((c.y * c.radius**2 for c in placed)) / area)  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_middle)  #20 (line in Coconut source)


def _touching(c: _Circle, d: _Circle) -> bool:  #29 (line in Coconut source)
    return _math.hypot(d.x - c.x, d.y - c.y) <= (c.radius + d.radius) * (1 + _eps)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_touching)  #29 (line in Coconut source)


def _near(r: float, c: _Circle, d: _Circle) -> T.List[(_coconut.typing.Tuple[float, float])]:  #33 (line in Coconut source)
    """The places where a circle with radius r touches both c and d."""  #34 (line in Coconut source)
    base = _math.hypot(d.x - c.x, d.y - c.y)  #35 (line in Coconut source)
    lat1, lat2 = c.radius + r, d.radius + r  #36 (line in Coconut source)
    along = (base**2 + lat1**2 - lat2**2) / (2 * base)  #37 (line in Coconut source)
    h = _math.sqrt(abs(lat1**2 - along**2))  #38 (line in Coconut source)
    ux, uy = (d.x - c.x) / base, (d.y - c.y) / base  #39 (line in Coconut source)
    x, y = c.x + along * ux, c.y + along * uy  #40 (line in Coconut source)
    return [(x + h * uy, y - h * ux), (x - h * uy, y + h * ux)]  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_near)  #33 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    def _place(done: (_coconut.typing.Tuple[T.List[_Circle], T.List[(_coconut.typing.Tuple[_Circle, _Circle])]]), circle: (_coconut.typing.Tuple[float, T.Any])) -> (_coconut.typing.Tuple[T.List[_Circle], T.List[(_coconut.typing.Tuple[_Circle, _Circle])]]):  #44 (line in Coconut source)
        """Puts one more circle as close to the middle as there's room for it."""  #44 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #44 (line in Coconut source)
            if _coconut.isinstance(done, _coconut.tuple) and _coconut.len(done) == 2:  #44 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = done[0]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 0:  #44 (line in Coconut source)
                    if _coconut.isinstance(circle, _coconut.tuple) and _coconut.len(circle) == 2:  #44 (line in Coconut source)
                        pass  #44 (line in Coconut source)
                    else:  #44 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(circle, circle if not _coconut.isinstance(circle, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #44 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 1:  #44 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #44 (line in Coconut source)
                    if _coconut.isinstance(circle, _coconut.tuple) and _coconut.len(circle) == 2:  #44 (line in Coconut source)
                        pass  #44 (line in Coconut source)
                    else:  #44 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(circle, circle if not _coconut.isinstance(circle, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #44 (line in Coconut source)
                    if _coconut.isinstance(circle, _coconut.tuple) and _coconut.len(circle) == 2:  #44 (line in Coconut source)
                        pass  #44 (line in Coconut source)
                    else:  #44 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(circle, circle if not _coconut.isinstance(circle, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #44 (line in Coconut source)
            else:  #44 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(done, done if not _coconut.isinstance(done, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #44 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((done,)))  #50 (line in Coconut source)
        _coconut_case_item_0 = done  #50 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((circle,)))  #50 (line in Coconut source)
        _coconut_case_item_1 = circle  #50 (line in Coconut source)
        if _coconut.bool():  #50 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #50 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #50 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #50 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #50 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #50 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #50 (line in Coconut source)
            _coconut_case_pairs_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
            _coconut_case_r_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
            return ([_Circle(_coconut_case_r_0, 0, 0, _coconut_case_x_0),], _coconut_case_pairs_0)  #50 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((done,)))  #51 (line in Coconut source)
        _coconut_case_item_3 = done  #51 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((circle,)))  #51 (line in Coconut source)
        _coconut_case_item_4 = circle  #51 (line in Coconut source)
        if _coconut.bool():  #51 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #51 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #51 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #51 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #51 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #51 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #51 (line in Coconut source)
            _coconut_case_c_0 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            _coconut_case_r_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            _coconut_case_new_0 = _Circle(_coconut_case_r_1, _coconut_case_c_0.x + _coconut_case_r_1 + _coconut_case_c_0.radius, _coconut_case_c_0.y, _coconut_case_x_1)  #52 (line in Coconut source)
            return ([_coconut_case_new_0, _coconut_case_c_0], [(_coconut_case_new_0, _coconut_case_c_0),])  #53 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((done,)))  #54 (line in Coconut source)
        _coconut_case_item_6 = done  #54 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((circle,)))  #54 (line in Coconut source)
        _coconut_case_item_7 = circle  #54 (line in Coconut source)
        if _coconut.bool():  #54 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #54 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #54 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #54 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #54 (line in Coconut source)
            placed = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            _coconut_case_pairs_1 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            _coconut_case_r_2 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            mx, my = _middle(placed)  #55 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_math.hypot(mx - px, my - py)) for [px, py] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
            else:  #56 (line in Coconut source)
                @_coconut_tco  #56 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #56 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
                    if TYPE_CHECKING:  #56 (line in Coconut source)
                        _coconut_match_set_name_px = _coconut.unmatched  #56 (line in Coconut source)
                        _coconut_match_set_name_py = _coconut.unmatched  #56 (line in Coconut source)
                        px = _coconut.unmatched  #58 (line in Coconut source)
                        py = _coconut.unmatched  #58 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #56 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((px, py))', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #56 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #56 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((px, py))', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
                    _coconut_match_set_name_px = _coconut_match_temp_0[0]  #56 (line in Coconut source)
                    _coconut_match_set_name_py = _coconut_match_temp_0[1]  #56 (line in Coconut source)
                    if _coconut_match_kwargs:  #56 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((px, py))', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
                    px = _coconut_match_set_name_px  #56 (line in Coconut source)
                    py = _coconut_match_set_name_py  #56 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #56 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((px, py))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)
                    return _coconut_tail_call_of(_math.hypot)(mx - px, my - py)  #58 (line in Coconut source)

            places = sorted(  #56 (line in Coconut source)
                (place for c, d in _coconut_case_pairs_1 for place in _near(_coconut_case_r_2, c, d)),  #57 (line in Coconut source)
                key=(((lambda _coconut_lambda_arg_0: ([(_math.hypot(mx - px, my - py)) for [px, py] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #58 (line in Coconut source)
            fits = (  #60 (line in Coconut source)
                (px, py)  #61 (line in Coconut source)
                for px, py in places  #62 (line in Coconut source)
                if all(  #63 (line in Coconut source)
                    (_math.hypot(c.x - px, c.y - py) >= (_coconut_case_r_2 + c.radius) * (1 - _eps)  #64 (line in Coconut source)
                    for c in placed)))  #65 (line in Coconut source)
            place = next(fits, None)  #68 (line in Coconut source)
            if place is None:  #69 (line in Coconut source)
                error("packCircles: The end of the real plane has been reached?")  #70 (line in Coconut source)
            _coconut_case_new_1 = _Circle(_coconut_case_r_2, *place, _coconut_case_x_2)  #71 (line in Coconut source)
            return ([_coconut_case_new_1,] + placed, [(_coconut_case_new_1, c) for c in placed if _touching(_coconut_case_new_1, c)] + _coconut_case_pairs_1)  #72 (line in Coconut source)


        raise _coconut.NotImplementedError  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    @_coconut_match_params('2 done, circle', {"done": '(_coconut.typing.Tuple[T.List[_Circle], T.List[(_coconut.typing.Tuple[_Circle, _Circle])]])', "circle": '(_coconut.typing.Tuple[float, T.Any])', "return": '(_coconut.typing.Tuple[T.List[_Circle], T.List[(_coconut.typing.Tuple[_Circle, _Circle])]])'})  #44 (line in Coconut source)
    def _place(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """Puts one more circle as close to the middle as there's room for it."""  #44 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if not TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #50 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_case_fact_0 == 2 else -1  #50 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #50 (line in Coconut source)
                if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #50 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2) and ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #50 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_1[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_pairs = _coconut_match_temp_1[1]  #50 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_2[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[1]  #50 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 0):  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    pairs = _coconut_match_set_name_pairs  #50 (line in Coconut source)
                    r = _coconut_match_set_name_r  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #50 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(([], pairs), (r, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)

                    return ([_Circle(r, 0, 0, x),], pairs)  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #51 (line in Coconut source)
                if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2) and ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #51 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_5[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #51 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 1):  #51 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_6[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    c = _coconut_match_set_name_c  #51 (line in Coconut source)
                    r = _coconut_match_set_name_r  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #51 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(([c], _), (r, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)

                    new = _Circle(r, c.x + r + c.radius, c.y, x)  #52 (line in Coconut source)
                    return ([new, c], [(new, c),])  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #54 (line in Coconut source)
                if _coconut_match_args_len == 2:  #54 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #54 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2) and ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #54 (line in Coconut source)
                        _coconut_match_set_name_placed = _coconut_match_temp_7[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_pairs = _coconut_match_temp_7[1]  #54 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_8[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[1]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    placed = _coconut_match_set_name_placed  #54 (line in Coconut source)
                    pairs = _coconut_match_set_name_pairs  #54 (line in Coconut source)
                    r = _coconut_match_set_name_r  #54 (line in Coconut source)
                    x = _coconut_match_set_name_x  #54 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #54 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((placed, pairs), (r, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)

                    mx, my = _middle(placed)  #55 (line in Coconut source)
                    if TYPE_CHECKING:  #56 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_math.hypot(mx - px, my - py)) for [px, py] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
                    else:  #56 (line in Coconut source)
                        @_coconut_tco  #56 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #56 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
                            if TYPE_CHECKING:  #56 (line in Coconut source)
                                _coconut_match_set_name_px = _coconut.unmatched  #56 (line in Coconut source)
                                _coconut_match_set_name_py = _coconut.unmatched  #56 (line in Coconut source)
                                px = _coconut.unmatched  #58 (line in Coconut source)
                                py = _coconut.unmatched  #58 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #56 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((px, py))', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_args[0]  #56 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #56 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((px, py))', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
                            _coconut_match_set_name_px = _coconut_match_temp_0[0]  #56 (line in Coconut source)
                            _coconut_match_set_name_py = _coconut_match_temp_0[1]  #56 (line in Coconut source)
                            if _coconut_match_kwargs:  #56 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((px, py))', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
                            px = _coconut_match_set_name_px  #56 (line in Coconut source)
                            py = _coconut_match_set_name_py  #56 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #56 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((px, py))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)
                            return _coconut_tail_call_of(_math.hypot)(mx - px, my - py)  #58 (line in Coconut source)

                    places = sorted(  #56 (line in Coconut source)
                        (place for c, d in pairs for place in _near(r, c, d)),  #57 (line in Coconut source)
                        key=(((lambda _coconut_lambda_arg_0: ([(_math.hypot(mx - px, my - py)) for [px, py] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #58 (line in Coconut source)
                    fits = (  #60 (line in Coconut source)
                        (px, py)  #61 (line in Coconut source)
                        for px, py in places  #62 (line in Coconut source)
                        if all(  #63 (line in Coconut source)
                            (_math.hypot(c.x - px, c.y - py) >= (r + c.radius) * (1 - _eps)  #64 (line in Coconut source)
                            for c in placed)))  #65 (line in Coconut source)
                    place = next(fits, None)  #68 (line in Coconut source)
                    if place is None:  #69 (line in Coconut source)
                        error("packCircles: The end of the real plane has been reached?")  #70 (line in Coconut source)
                    new = _Circle(r, *place, x)  #71 (line in Coconut source)
                    return ([new,] + placed, [(new, c) for c in placed if _touching(new, c)] + pairs)  #72 (line in Coconut source)



        if _coconut_match_check_0 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _place', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #75 (line in Coconut source)

def packCircles(radiusFunction: _coconut.typing.Callable[[_coconut_typevar_A_0], float], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, (_coconut.typing.Tuple[float, float])])]:  #75 (line in Coconut source)
    """
    packCircles :: (a -> Double) -> [a] -> [(a, (Double, Double))]
    -- where to put the middle of each thing, given the radius of a circle
    --  around it, with the smallest first. Their middle is at (0, 0)
    """  #80 (line in Coconut source)
    circles = sorted(((radiusFunction(x), x) for x in xs), key=_coconut.operator.itemgetter((0)))  #81 (line in Coconut source)
    if not circles:  #82 (line in Coconut source)
        return []  #83 (line in Coconut source)
    placed = reduce(_place, reversed(circles), ([], []))[0]  #84 (line in Coconut source)
    mx, my = _middle(placed)  #85 (line in Coconut source)
    return [(c.of, (c.x - mx, c.y - my)) for c in placed]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packCircles)  #75 (line in Coconut source)


__all__ = ["packCircles",]  #89 (line in Coconut source)
