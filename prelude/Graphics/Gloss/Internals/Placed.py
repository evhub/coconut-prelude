#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8cc8fbb2

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Graphics/Gloss/Internals/Placed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Internals.Placed: the parts of a picture, each with its color and
where it goes, which is what both a window and an image draw.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import math as _math  #6 (line in Coconut source)

from prelude.Graphics.Gloss.Data.Color import black  #8 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Color import Color  #8 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Blank  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Colored  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Picture  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Pictures  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Point  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Rotate  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Scale  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Picture import Translate  #9 (line in Coconut source)
from prelude.Graphics.Gloss.Geometry.Angle import degToRad  #12 (line in Coconut source)

#: from a picture's points to the window's: (a, b, c, d, e, f) takes (x, y) to
#: (a * x + c * y + e, b * x + d * y + f)
if TYPE_CHECKING:  #16 (line in Coconut source)
    Matrix = _coconut.TypeAliasType("Matrix", '(_coconut.typing.Tuple[float, float, float, float, float, float])')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    Matrix = _coconut_type_alias('Matrix', '(_coconut.typing.Tuple[float, float, float, float, float, float])', _coconut.globals())  #16 (line in Coconut source)


identity: Matrix = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)  #18 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #18 (line in Coconut source)


def _translated(m: Matrix, x: float, y: float) -> Matrix:  #21 (line in Coconut source)
    _coconut_where_a_0, _coconut_where_b_0, _coconut_where_c_0, _coconut_where_d_0, _coconut_where_e_0, _coconut_where_f_0 = m  #23 (line in Coconut source)


    return (_coconut_where_a_0, _coconut_where_b_0, _coconut_where_c_0, _coconut_where_d_0, _coconut_where_a_0 * x + _coconut_where_c_0 * y + _coconut_where_e_0, _coconut_where_b_0 * x + _coconut_where_d_0 * y + _coconut_where_f_0)  #22 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_translated)  #21 (line in Coconut source)


def _rotated(m: Matrix, angle: float) -> Matrix:  #26 (line in Coconut source)
    """(clockwise, as the angle is in a picture)"""  #27 (line in Coconut source)
    _coconut_where_a_1, _coconut_where_b_1, _coconut_where_c_1, _coconut_where_d_1, _coconut_where_e_1, _coconut_where_f_1 = m  #36 (line in Coconut source)
    _coconut_where_cos_0, _coconut_where_sin_0 = _math.cos(degToRad(angle)), _math.sin(degToRad(angle))  #37 (line in Coconut source)


    return (_coconut_where_a_1 * _coconut_where_cos_0 - _coconut_where_c_1 * _coconut_where_sin_0, _coconut_where_b_1 * _coconut_where_cos_0 - _coconut_where_d_1 * _coconut_where_sin_0, _coconut_where_a_1 * _coconut_where_sin_0 + _coconut_where_c_1 * _coconut_where_cos_0, _coconut_where_b_1 * _coconut_where_sin_0 + _coconut_where_d_1 * _coconut_where_cos_0, _coconut_where_e_1, _coconut_where_f_1)  #28 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rotated)  #26 (line in Coconut source)


def _scaled(m: Matrix, x: float, y: float) -> Matrix:  #40 (line in Coconut source)
    _coconut_where_a_2, _coconut_where_b_2, _coconut_where_c_2, _coconut_where_d_2, _coconut_where_e_2, _coconut_where_f_2 = m  #42 (line in Coconut source)


    return (_coconut_where_a_2 * x, _coconut_where_b_2 * x, _coconut_where_c_2 * y, _coconut_where_d_2 * y, _coconut_where_e_2, _coconut_where_f_2)  #41 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scaled)  #40 (line in Coconut source)


def transformed(m: Matrix, p: Point) -> Point:  #45 (line in Coconut source)
    _coconut_where_a_3, _coconut_where_b_3, _coconut_where_c_3, _coconut_where_d_3, _coconut_where_e_3, _coconut_where_f_3 = m  #47 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_y_0 = p  #48 (line in Coconut source)


    return (_coconut_where_a_3 * _coconut_where_x_0 + _coconut_where_c_3 * _coconut_where_y_0 + _coconut_where_e_3, _coconut_where_b_3 * _coconut_where_x_0 + _coconut_where_d_3 * _coconut_where_y_0 + _coconut_where_f_3)  #46 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformed)  #45 (line in Coconut source)


def scaleOf(m: Matrix) -> float:  #51 (line in Coconut source)
    """How much bigger things get, at the most."""  #52 (line in Coconut source)
    return max(_math.hypot(m[0], m[1]), _math.hypot(m[2], m[3]))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleOf)  #51 (line in Coconut source)


class Placed(_coconut.NamedTuple("Placed", [("color", 'Color'), ("matrix", 'Matrix'), ("picture", 'Picture')])):  #56 (line in Coconut source)
    """A picture that has no others inside it, with its color, and where it goes."""  #57 (line in Coconut source)


    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('color', 'matrix', 'picture')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        color: Color  #56 (line in Coconut source)
        matrix: Matrix  #56 (line in Coconut source)
        picture: Picture  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color, matrix, picture,) = _coconut.data_field_getters(3)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color', 'matrix', 'picture'))  #56 (line in Coconut source)

if TYPE_CHECKING:  #60 (line in Coconut source)
    _Todo = _coconut.TypeAliasType("_Todo", '_coconut.typing.Optional[(_coconut.typing.Tuple[Placed, _Todo])]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _Todo = _coconut_type_alias('_Todo', '_coconut.typing.Optional[(_coconut.typing.Tuple[Placed, _Todo])]', _coconut.globals())  #60 (line in Coconut source)



@_coconut_tco  #63 (line in Coconut source)
def placed(picture: Picture) -> _coconut.typing.Iterable[Placed]:  #63 (line in Coconut source)
    """The parts of a picture, from the back to the front."""  #64 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_next_part, (Placed(black, identity, picture), None))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(placed)  #63 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _next_part(todo: _Todo) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Placed, _Todo])]:  #68 (line in Coconut source)
    """The first part of what's still to draw (a stack, as pictures can be nested deeply), and the rest."""  #69 (line in Coconut source)
    while True:  #68 (line in Coconut source)
        if todo is None:  #70 (line in Coconut source)
            return None  #71 (line in Coconut source)
        _coconut_match_to_0 = todo[0]  #72 (line in Coconut source)
        _coconut_match_check_0 = False  #72 (line in Coconut source)
        if TYPE_CHECKING:  #72 (line in Coconut source)
            _coconut_match_set_name_c = _coconut.unmatched  #72 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #72 (line in Coconut source)
            _coconut_match_set_name_picture = _coconut.unmatched  #72 (line in Coconut source)
            c = _coconut.unmatched  #72 (line in Coconut source)
            m = _coconut.unmatched  #72 (line in Coconut source)
            picture = _coconut.unmatched  #72 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Placed):  #72 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_to_0 if _coconut_type(_coconut_match_to_0) is Placed and _coconut.len(_coconut_match_to_0) == 3 else _coconut_match_data_fields(_coconut_match_to_0, Placed, 'Placed', 3)  #72 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #72 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_0[0]  #72 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_0[1]  #72 (line in Coconut source)
                _coconut_match_set_name_picture = _coconut_match_temp_0[2]  #72 (line in Coconut source)
                _coconut_match_check_0 = True  #72 (line in Coconut source)
        if _coconut_match_check_0:  #72 (line in Coconut source)
            c = _coconut_match_set_name_c  #72 (line in Coconut source)
            m = _coconut_match_set_name_m  #72 (line in Coconut source)
            picture = _coconut_match_set_name_picture  #72 (line in Coconut source)
        if _coconut_match_check_0 is False:  #72 (line in Coconut source)
            raise _coconut_MatchError('Placed(c, m, picture) = todo[0]', _coconut_match_to_0)  #72 (line in Coconut source)
        elif TYPE_CHECKING:  #72 (line in Coconut source)
            assert _coconut.isinstance(todo[0], Placed)  #72 (line in Coconut source)

        rest: _Todo = todo[1]  #73 (line in Coconut source)
        _coconut_case_match_to_0 = picture  #74 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #75 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Blank if TYPE_CHECKING or _coconut_type(Blank) is _coconut_type else _coconut_checkable(Blank)):  #75 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Blank, 'Blank', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #75 (line in Coconut source)
                _coconut_case_match_check_0 = True  #75 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
            try:  #76 (line in Coconut source)
                _coconut_tre_check_0 = _next_part is _coconut_recursive_func_0  #76 (line in Coconut source)
            except _coconut.NameError:  #76 (line in Coconut source)
                _coconut_tre_check_0 = False  #76 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #76 (line in Coconut source)
                (todo,) = (rest,)  #76 (line in Coconut source)
                continue  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                return _coconut_tail_call_of(_next_part)(rest)  #76 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #77 (line in Coconut source)
                xs = _coconut.unmatched  #77 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Pictures if TYPE_CHECKING or _coconut_type(Pictures) is _coconut_type else _coconut_checkable(Pictures)):  #77 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Pictures, 'Pictures', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #77 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_2[0]  #77 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_case_match_check_0:  #77 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #77 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
                return _coconut_tail_call_of(_next_part)(  #78 (line in Coconut source)
                    reduce(lambda later, x: (Placed(c, m, x), later), reversed(xs), rest))  #79 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
                _coconut_match_set_name_new = _coconut.unmatched  #81 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #81 (line in Coconut source)
                new = _coconut.unmatched  #81 (line in Coconut source)
                x = _coconut.unmatched  #81 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Colored if TYPE_CHECKING or _coconut_type(Colored) is _coconut_type else _coconut_checkable(Colored)):  #81 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Colored, 'Colored', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #81 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_3[0]  #81 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[1]  #81 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_case_match_check_0:  #81 (line in Coconut source)
                new = _coconut_match_set_name_new  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
                return _coconut_tail_call_of(_next_part)((Placed(new, m, x), rest))  #82 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
                _coconut_match_set_name_dx = _coconut.unmatched  #83 (line in Coconut source)
                _coconut_match_set_name_dy = _coconut.unmatched  #83 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #83 (line in Coconut source)
                dx = _coconut.unmatched  #83 (line in Coconut source)
                dy = _coconut.unmatched  #83 (line in Coconut source)
                x = _coconut.unmatched  #83 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Translate if TYPE_CHECKING or _coconut_type(Translate) is _coconut_type else _coconut_checkable(Translate)):  #83 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Translate, 'Translate', 3)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #83 (line in Coconut source)
                    _coconut_match_set_name_dx = _coconut_match_temp_4[0]  #83 (line in Coconut source)
                    _coconut_match_set_name_dy = _coconut_match_temp_4[1]  #83 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4[2]  #83 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_case_match_check_0:  #83 (line in Coconut source)
                dx = _coconut_match_set_name_dx  #83 (line in Coconut source)
                dy = _coconut_match_set_name_dy  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #83 (line in Coconut source)
                return _coconut_tail_call_of(_next_part)((Placed(c, _translated(m, dx, dy), x), rest))  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #85 (line in Coconut source)
                _coconut_match_set_name_angle = _coconut.unmatched  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #85 (line in Coconut source)
                angle = _coconut.unmatched  #85 (line in Coconut source)
                x = _coconut.unmatched  #85 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Rotate if TYPE_CHECKING or _coconut_type(Rotate) is _coconut_type else _coconut_checkable(Rotate)):  #85 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Rotate, 'Rotate', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #85 (line in Coconut source)
                    _coconut_match_set_name_angle = _coconut_match_temp_5[0]  #85 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[1]  #85 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_case_match_check_0:  #85 (line in Coconut source)
                angle = _coconut_match_set_name_angle  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #85 (line in Coconut source)
                return _coconut_tail_call_of(_next_part)((Placed(c, _rotated(m, angle), x), rest))  #86 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #87 (line in Coconut source)
                _coconut_match_set_name_sx = _coconut.unmatched  #87 (line in Coconut source)
                _coconut_match_set_name_sy = _coconut.unmatched  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #87 (line in Coconut source)
                sx = _coconut.unmatched  #87 (line in Coconut source)
                sy = _coconut.unmatched  #87 (line in Coconut source)
                x = _coconut.unmatched  #87 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Scale if TYPE_CHECKING or _coconut_type(Scale) is _coconut_type else _coconut_checkable(Scale)):  #87 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Scale, 'Scale', 3)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #87 (line in Coconut source)
                    _coconut_match_set_name_sx = _coconut_match_temp_6[0]  #87 (line in Coconut source)
                    _coconut_match_set_name_sy = _coconut_match_temp_6[1]  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6[2]  #87 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_case_match_check_0:  #87 (line in Coconut source)
                sx = _coconut_match_set_name_sx  #87 (line in Coconut source)
                sy = _coconut_match_set_name_sy  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
                return _coconut_tail_call_of(_next_part)((Placed(c, _scaled(m, sx, sy), x), rest))  #88 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #89 (line in Coconut source)
            return todo  #90 (line in Coconut source)
        return None  #68 (line in Coconut source)

_coconut_recursive_func_0 = _next_part  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_part)  #68 (line in Coconut source)


def sweep(start: float, end: float) -> (_coconut.typing.Tuple[float, float]):  #93 (line in Coconut source)
    """Where an arc starts, and how far it goes on counter-clockwise, in radians."""  #94 (line in Coconut source)
    return (degToRad(start), degToRad(0 if start == end else (end - start) % 360 or 360))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sweep)  #93 (line in Coconut source)


__all__ = ["Matrix", "identity", "transformed", "scaleOf", "Placed", "placed", "sweep"]  #98 (line in Coconut source)
