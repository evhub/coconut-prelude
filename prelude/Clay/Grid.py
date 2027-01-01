#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xda78058e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Clay/Grid.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Grid (from the clay package): grids.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re as _re  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Clay.Property import noCommas  #8 (line in Coconut source)
from prelude.Clay.Property import plain  #8 (line in Coconut source)
from prelude.Clay.Property import value  #8 (line in Coconut source)
from prelude.Clay.Property import Value  #8 (line in Coconut source)
from prelude.Clay.Size import _length  #9 (line in Coconut source)
from prelude.Clay.Size import Length  #9 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #10 (line in Coconut source)
from prelude.Clay.Stylesheet import key  #10 (line in Coconut source)

#: gridGap :: Size a -> Css
gridGap: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "grid-gap"), 0, False))  #13 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #13 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def gridTemplateColumns(sizes: _coconut.typing.Sequence[Length]) -> Css:  #16 (line in Coconut source)
    """
    gridTemplateColumns :: [Size a] -> Css
    """  #19 (line in Coconut source)
    return _coconut_tail_call_of(key)("grid-template-columns", noCommas(map(_length, sizes)))  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridTemplateColumns)  #16 (line in Coconut source)


class _coconut_union_GridLine(_coconut.union_base):  #23 (line in Coconut source)
    """
    data GridLine
    -- where in a grid something starts or ends. A number or a name can be given instead, or both:
    --  ("area", 4) is the fourth line with that name
    """  #28 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Coordinate], _coconut.typing.Type[GridLineCustomIdent], _coconut.typing.Type[Span]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GridLine]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('Coordinate', 'GridLineCustomIdent', 'Span')  #23 (line in Coconut source)

    @_coconut_tco  #34 (line in Coconut source)
    def __value__(self: GridLine) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
        _coconut_case_match_to_0 = self  #34 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
        if TYPE_CHECKING:  #35 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #35 (line in Coconut source)
            _coconut_match_set_name_line = _coconut.unmatched  #35 (line in Coconut source)
            line = _coconut.unmatched  #35 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Coordinate):  #35 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Coordinate and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Coordinate, 'Coordinate', 1)  #35 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #35 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_0[0]  #35 (line in Coconut source)
                _coconut_case_match_check_0 = True  #35 (line in Coconut source)
        if _coconut_case_match_check_0:  #35 (line in Coconut source)
            line = _coconut_match_set_name_line  #35 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #35 (line in Coconut source)
            return _coconut_tail_call_of(Value)(str(line))  #35 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #36 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #36 (line in Coconut source)
                _coconut_match_set_name_line = _coconut.unmatched  #36 (line in Coconut source)
                name = _coconut.unmatched  #36 (line in Coconut source)
                line = _coconut.unmatched  #36 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, GridLineCustomIdent):  #36 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is GridLineCustomIdent and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, GridLineCustomIdent, 'GridLineCustomIdent', 2)  #36 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #36 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_1[0]  #36 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_1[1]  #36 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_case_match_check_0:  #36 (line in Coconut source)
                name = _coconut_match_set_name_name  #36 (line in Coconut source)
                line = _coconut_match_set_name_line  #36 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #36 (line in Coconut source)
                return _coconut_tail_call_of(_spaced)(_checked(name), line)  #36 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #37 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #37 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut.unmatched  #37 (line in Coconut source)
                name = _coconut.unmatched  #37 (line in Coconut source)
                lines = _coconut.unmatched  #37 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Span):  #37 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Span and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Span, 'Span', 2)  #37 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #37 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_2[0]  #37 (line in Coconut source)
                    _coconut_match_set_name_lines = _coconut_match_temp_2[1]  #37 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_case_match_check_0:  #37 (line in Coconut source)
                name = _coconut_match_set_name_name  #37 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #37 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #37 (line in Coconut source)
                return _coconut_tail_call_of(_spaced)("span", None if name is None else _checked(name), lines)  #38 (line in Coconut source)


        #: anything that can say where in a grid something is
        if _coconut_case_match_check_0 is False:  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #34 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Coordinate) or _coconut.isinstance(_coconut_case_match_to_0, GridLineCustomIdent) or _coconut.isinstance(_coconut_case_match_to_0, Span):  #34 (line in Coconut source)
                    _coconut.match_already_handled()  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #34 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #34 (line in Coconut source)

        raise _coconut_MatchError('def __value__(self) -> Value = match self:', _coconut_case_match_to_0)  #34 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #23 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GridLine = _coconut.class_named(_coconut_py_str('GridLine'))(_coconut_union_GridLine)  #23 (line in Coconut source)
class Coordinate(_coconut_union_GridLine, _coconut.NamedTuple("Coordinate", [("line", 'int')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('line',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        line: int  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line',))  #29 (line in Coconut source)
class GridLineCustomIdent(_coconut_union_GridLine, _coconut.NamedTuple("GridLineCustomIdent", [("name", 'str'), ("line", '_coconut.typing.Optional[int]')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('name', 'line')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        name: str  #30 (line in Coconut source)
        line: _coconut.typing.Optional[int]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, line,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    def __new__(cls, name: str, line: _coconut.typing.Optional[int]=None):  #30 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, line))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #30 (line in Coconut source)
        _field_defaults = {"line": __new__.__defaults__[0]}  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'line'))  #30 (line in Coconut source)
class Span(_coconut_union_GridLine, _coconut.NamedTuple("Span", [("name", '_coconut.typing.Optional[str]'), ("lines", '_coconut.typing.Optional[int]')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('name', 'lines')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        name: _coconut.typing.Optional[str]  #31 (line in Coconut source)
        lines: _coconut.typing.Optional[int]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, lines,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    def __new__(cls, name: _coconut.typing.Optional[str]=None, lines: _coconut.typing.Optional[int]=None):  #31 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, lines))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #31 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0], "lines": __new__.__defaults__[1]}  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'lines'))  #31 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    GridLine: _coconut.typing.TypeAlias = Coordinate | GridLineCustomIdent | Span  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_GridLine.__union_variants__ = (Coordinate, GridLineCustomIdent, Span)  #23 (line in Coconut source)
    _coconut_union_GridLine.__union__ = _coconut_union_GridLine  #23 (line in Coconut source)
    GridLine = _coconut_union_GridLine  #23 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    ToGridLine = _coconut.TypeAliasType("ToGridLine", '_coconut.typing.Union[GridLine, int, str, (_coconut.typing.Tuple[str, int]), Value]')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    ToGridLine = _coconut_type_alias('ToGridLine', '_coconut.typing.Union[GridLine, int, str, (_coconut.typing.Tuple[str, int]), Value]', _coconut.globals())  #42 (line in Coconut source)



@_coconut_tco  #45 (line in Coconut source)
def _spaced(*parts: T.Any) -> Value:  #45 (line in Coconut source)
    return _coconut_tail_call_of(Value)(  #45 (line in Coconut source)
        " ".join([str(x) for x in parts if x is not None]))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spaced)  #45 (line in Coconut source)


def _checked(name: str) -> str:  #50 (line in Coconut source)
    """The name of a line, if CSS allows it."""  #51 (line in Coconut source)
    if name == "span" or _re.match("$|[0-9]|--|-[0-9]", name):  #52 (line in Coconut source)
        raise ValueError(f"a line of a grid can't have the name {name!r}")  #53 (line in Coconut source)
    return name  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #50 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    def toGridLine(x: ToGridLine) -> _coconut.typing.Union[GridLine, Value]:  #57 (line in Coconut source)
        """
    toGridLine :: ToGridLine a => a -> GridLine
    """  #57 (line in Coconut source)

        if (x == 0 or _coconut.isinstance(x, Coordinate) and x.line == 0):  #62 (line in Coconut source)
            raise ValueError("the lines of a grid are counted from 1 (or back from -1)")  #63 (line in Coconut source)
        if _coconut.isinstance(x, Span):  #64 (line in Coconut source)
            lines = _coconut_sentinel  #64 (line in Coconut source)
            if lines is not None and lines < 1:  #64 (line in Coconut source)
                raise ValueError("a span has to be 1 or more")  #65 (line in Coconut source)
        if _coconut.bool():  #66 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #66 (line in Coconut source)
            return _coconut_case_x_0  #66 (line in Coconut source)
        if _coconut.isinstance(x, int):  #67 (line in Coconut source)
            _coconut_case_x_1 = x  #67 (line in Coconut source)
            return Coordinate(_coconut_case_x_1)  #67 (line in Coconut source)
        if _coconut.isinstance(x, str):  #68 (line in Coconut source)
            _coconut_case_x_2 = x  #68 (line in Coconut source)
            return GridLineCustomIdent(_coconut_case_x_2)  #68 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #69 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 2 and _coconut.bool():  #69 (line in Coconut source)
            name = line = _coconut_sentinel  #69 (line in Coconut source)
            _coconut_case_item_0 = x[0]  # pyright: ignore[reportGeneralTypeIssues]  #69 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, str)  #70 (line in Coconut source)
            _coconut_case_item_1 = x[1]  # pyright: ignore[reportGeneralTypeIssues]  #69 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, int)  #70 (line in Coconut source)
            return GridLineCustomIdent(name, line)  #71 (line in Coconut source)


        raise _coconut.NotImplementedError  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'ToGridLine', "return": '_coconut.typing.Union[GridLine, Value]'})  #57 (line in Coconut source)
    def toGridLine(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """
    toGridLine :: ToGridLine a => a -> GridLine
    """  #57 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #57 (line in Coconut source)
        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                _coconut_match_check_0 = False  #62 (line in Coconut source)
                if not _coconut_match_check_0:  #62 (line in Coconut source)
                    if _coconut_match_temp_3 == 0:  #62 (line in Coconut source)
                        _coconut_match_check_0 = True  #62 (line in Coconut source)

                if not _coconut_match_check_0:  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Coordinate):  #62 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Coordinate and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Coordinate, 'Coordinate', 1)  #62 (line in Coconut source)
                        if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_4[0] == 0):  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)

            if _coconut_match_check_0:  #62 (line in Coconut source)

                raise ValueError("the lines of a grid are counted from 1 (or back from -1)")  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Span):  #64 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Span and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, Span, 'Span', 2)  #64 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_6[1]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #64 (line in Coconut source)
                if lines is not None and lines < 1:  #64 (line in Coconut source)

                    raise ValueError("a span has to be 1 or more")  #65 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut_match_check_0 = False  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #66 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, (Coordinate, GridLineCustomIdent, Span, Value)):  #66 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #66 (line in Coconut source)
                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                        _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                x = _coconut_match_set_name_x  #66 (line in Coconut source)

                return x  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #67 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_8, int):  #67 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)

                return Coordinate(x)  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_9, str):  #68 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                x = _coconut_match_set_name_x  #68 (line in Coconut source)

                return GridLineCustomIdent(x)  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #69 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2) and ((_coconut.isinstance)(_coconut_match_temp_10[0], str)):  #69 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_10[0]  #69 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_10[1], int):  #69 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_10[1]  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                name = _coconut_match_set_name_name  #69 (line in Coconut source)
                line = _coconut_match_set_name_line  #69 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #69 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name `isinstance` str, line `isinstance` int))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)

                return GridLineCustomIdent(name, line)  #71 (line in Coconut source)



        if _coconut_match_check_0 is False:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toGridLine', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




if TYPE_CHECKING:  #74 (line in Coconut source)
    def span_(x: _coconut.typing.Union[int, str, (_coconut.typing.Tuple[str, int])]) -> GridLine:  #74 (line in Coconut source)
        """
    span_ :: ToSpan a => a -> GridLine
    -- how many lines something takes, or until which one it goes: span_(3), span_("area"), or
    --  span_(("area", 2))
    """  #74 (line in Coconut source)

        if _coconut.isinstance(x, int):  #81 (line in Coconut source)
            _coconut_case_x_3 = x  #81 (line in Coconut source)
            return Span(None, _coconut_case_x_3)  #81 (line in Coconut source)
        if _coconut.isinstance(x, str):  #82 (line in Coconut source)
            _coconut_case_x_4 = x  #82 (line in Coconut source)
            return Span(_coconut_case_x_4, None)  #82 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #83 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 2:  #83 (line in Coconut source)
            name = x[0]  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
            lines = x[1]  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
            return Span(name, lines)  #83 (line in Coconut source)


        raise _coconut.NotImplementedError  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[int, str, (_coconut.typing.Tuple[str, int])]', "return": 'GridLine'})  #74 (line in Coconut source)
    def span_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """
    span_ :: ToSpan a => a -> GridLine
    -- how many lines something takes, or until which one it goes: span_(3), span_("area"), or
    --  span_(("area", 2))
    """  #74 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #81 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, int):  #81 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)

                return Span(None, x)  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #82 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, str):  #82 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)

                return Span(x, None)  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #83 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #83 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13[0]  #83 (line in Coconut source)
                    _coconut_match_set_name_lines = _coconut_match_temp_13[1]  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                name = _coconut_match_set_name_name  #83 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #83 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #83 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, lines))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)

                return Span(name, lines)  #83 (line in Coconut source)



        if _coconut_match_check_1 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def span_', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




@_coconut_tco  #86 (line in Coconut source)
def _lines(name: str, most: int, lines: _coconut.typing.Sequence[ToGridLine]) -> Css:  #86 (line in Coconut source)
    if not 1 <= len(lines) <= most:  #87 (line in Coconut source)
        raise TypeError(f"{name} takes 1 to {most} lines, not {len(lines)}")  #88 (line in Coconut source)
    return _coconut_tail_call_of(key)(name, " / ".join([plain(value(toGridLine(x)).unValue) for x in lines]))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #86 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def gridArea(*lines: ToGridLine) -> Css:  #92 (line in Coconut source)
    """
    gridArea :: ToGridLines4 a => a -> Css
    -- where the rows and columns start, and then where they end. Haskell's a // b // c is a, b, c here
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(_lines)("grid-area", 4, lines)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridArea)  #92 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def gridColumn(*lines: ToGridLine) -> Css:  #100 (line in Coconut source)
    """
    gridColumn :: ToGridLines2 a => a -> Css
    -- where it starts, and maybe where it ends: gridColumn(span_(3), 6)
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(_lines)("grid-column", 2, lines)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridColumn)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def gridColumnStart(line: ToGridLine) -> Css:  #108 (line in Coconut source)
    """
    gridColumnStart :: ToGridLine a => a -> Css
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_lines)("grid-column-start", 1, [line,])  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridColumnStart)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def gridColumnEnd(line: ToGridLine) -> Css:  #115 (line in Coconut source)
    """
    gridColumnEnd :: ToGridLine a => a -> Css
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(_lines)("grid-column-end", 1, [line,])  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridColumnEnd)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def gridRow(*lines: ToGridLine) -> Css:  #122 (line in Coconut source)
    """
    gridRow :: ToGridLines2 a => a -> Css
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(_lines)("grid-row", 2, lines)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridRow)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def gridRowStart(line: ToGridLine) -> Css:  #129 (line in Coconut source)
    """
    gridRowStart :: ToGridLine a => a -> Css
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(_lines)("grid-row-start", 1, [line,])  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridRowStart)  #129 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def gridRowEnd(line: ToGridLine) -> Css:  #136 (line in Coconut source)
    """
    gridRowEnd :: ToGridLine a => a -> Css
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(_lines)("grid-row-end", 1, [line,])  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridRowEnd)  #136 (line in Coconut source)


__all__ = [  #143 (line in Coconut source)
    "gridGap",  #144 (line in Coconut source)
    "ToGridLine",  #145 (line in Coconut source)
    "gridTemplateColumns",  #146 (line in Coconut source)
    "GridLine",  #147 (line in Coconut source)
    "Coordinate",  #148 (line in Coconut source)
    "GridLineCustomIdent",  #149 (line in Coconut source)
    "Span",  #150 (line in Coconut source)
    "toGridLine",  #151 (line in Coconut source)
    "span_",  #152 (line in Coconut source)
    "gridArea",  #153 (line in Coconut source)
    "gridColumn",  #154 (line in Coconut source)
    "gridColumnStart",  #155 (line in Coconut source)
    "gridColumnEnd",  #156 (line in Coconut source)
    "gridRow",  #157 (line in Coconut source)
    "gridRowStart",  #158 (line in Coconut source)
    "gridRowEnd"]  #159 (line in Coconut source)
