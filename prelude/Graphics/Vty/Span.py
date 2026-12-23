#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x48c66932

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Graphics/Vty/Span.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Span: lines of the screen, as runs of text that all look the
same and holes between them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import error  #8 (line in Coconut source)
from prelude.Graphics.Text.Width import wcswidth  #9 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #10 (line in Coconut source)
from prelude.Graphics.Vty.Image.Internal import clipText  #11 (line in Coconut source)


class _coconut_union_SpanOp(_coconut.union_base):  #14 (line in Coconut source)
    """
    data SpanOp = TextSpan {textSpanAttr :: Attr, textSpanOutputWidth, textSpanCharWidth :: Int, textSpanText :: Text}
        | Skip Int -- a hole
        | RowEnd Int -- there's nothing in the rest of the line
    """  #19 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TextSpan], _coconut.typing.Type[Skip], _coconut.typing.Type[RowEnd]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SpanOp]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('TextSpan', 'Skip', 'RowEnd')  #14 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SpanOp'))(_coconut_union_SpanOp)  #14 (line in Coconut source)
class TextSpan(_coconut_union_SpanOp, _coconut.typing.NamedTuple("TextSpan", [("textSpanAttr", 'Attr'), ("textSpanOutputWidth", 'int'), ("textSpanCharWidth", 'int'), ("textSpanText", 'str')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('textSpanAttr', 'textSpanOutputWidth', 'textSpanCharWidth', 'textSpanText')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        textSpanAttr: Attr  #20 (line in Coconut source)
        textSpanOutputWidth: int  #20 (line in Coconut source)
        textSpanCharWidth: int  #20 (line in Coconut source)
        textSpanText: str  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (textSpanAttr, textSpanOutputWidth, textSpanCharWidth, textSpanText,) = _coconut.data_field_getters(4)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('textSpanAttr', 'textSpanOutputWidth', 'textSpanCharWidth', 'textSpanText'))  #20 (line in Coconut source)
class Skip(_coconut_union_SpanOp, _coconut.typing.NamedTuple("Skip", [("width", 'int')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('width',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        width: int  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #21 (line in Coconut source)
class RowEnd(_coconut_union_SpanOp, _coconut.typing.NamedTuple("RowEnd", [("width", 'int')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('width',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        width: int  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #22 (line in Coconut source)


#: type SpanOps = Vector SpanOp
if TYPE_CHECKING:  #14 (line in Coconut source)
    SpanOp = TextSpan | Skip | RowEnd  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_SpanOp.__union_variants__ = (TextSpan, Skip, RowEnd)  #14 (line in Coconut source)
    _coconut_union_SpanOp.__union__ = _coconut_union_SpanOp  #14 (line in Coconut source)
    SpanOp = _coconut_union_SpanOp  #14 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    SpanOps = _coconut.TypeAliasType("SpanOps", 'T.Tuple[SpanOp, ...]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    SpanOps = _coconut_type_alias('SpanOps', 'T.Tuple[SpanOp, ...]', _coconut.globals())  #26 (line in Coconut source)


#: type DisplayOps = Vector SpanOps
if TYPE_CHECKING:  #29 (line in Coconut source)
    DisplayOps = _coconut.TypeAliasType("DisplayOps", 'T.Tuple[SpanOps, ...]')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    DisplayOps = _coconut_type_alias('DisplayOps', 'T.Tuple[SpanOps, ...]', _coconut.globals())  #29 (line in Coconut source)



if TYPE_CHECKING:  #32 (line in Coconut source)
    def _width(op: SpanOp) -> int:  #32 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #32 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(op: SpanOp) -> None:  #32 (line in Coconut source)
        if _coconut.isinstance(op, TextSpan) or _coconut.isinstance(op, Skip) or _coconut.isinstance(op, RowEnd):  #32 (line in Coconut source)
            pass  #32 (line in Coconut source)
        else:  #32 (line in Coconut source)
            _coconut.match_must_be_total(op)  #32 (line in Coconut source)

else:  #32 (line in Coconut source)
    @_coconut_match_params('1 op', {"op": 'SpanOp', "return": 'int'})  #32 (line in Coconut source)
    def _width(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        if TYPE_CHECKING:  #32 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #32 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #34 (line in Coconut source)
                width = _coconut_sentinel  #34 (line in Coconut source)
            if _coconut_match_args_len == 1:  #34 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #34 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TextSpan):  #34 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TextSpan and _coconut.len(_coconut_match_temp_0) == 4 else _coconut_match_data_fields(_coconut_match_temp_0, TextSpan, 'TextSpan', 4)  #34 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #34 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_1[1]  #34 (line in Coconut source)
                        if not _coconut_match_kwargs:  #34 (line in Coconut source)
                            _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                width = _coconut_match_set_name_width  #34 (line in Coconut source)

                return width  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #35 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #35 (line in Coconut source)
                width = _coconut_sentinel  #35 (line in Coconut source)
            if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Skip):  #35 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Skip and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Skip, 'Skip', 1)  #35 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #35 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_3[0]  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                width = _coconut_match_set_name_width  #35 (line in Coconut source)

                return width  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #36 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #36 (line in Coconut source)
                width = _coconut_sentinel  #36 (line in Coconut source)
            if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, RowEnd):  #36 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is RowEnd and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, RowEnd, 'RowEnd', 1)  #36 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #36 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_5[0]  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                width = _coconut_match_set_name_width  #36 (line in Coconut source)

                return width  #36 (line in Coconut source)



        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _width:', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




def spanOpsAffectedColumns(ops: SpanOps) -> int:  #39 (line in Coconut source)
    """spanOpsAffectedColumns :: SpanOps -> Int -- how wide a line is"""  #40 (line in Coconut source)
    return sum(map(_width, ops))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanOpsAffectedColumns)  #39 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def splitOpsAt(columns: int, ops: SpanOps) -> (_coconut.typing.Tuple[SpanOps, SpanOps]):  #44 (line in Coconut source)
        """splitOpsAt :: Int -> SpanOps -> (SpanOps, SpanOps) -- the first columns, and the rest"""  #44 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    @_coconut_match_params('0 columns, ops', {"columns": 'int', "ops": 'SpanOps', "return": '(_coconut.typing.Tuple[SpanOps, SpanOps])'})  #45 (line in Coconut source)
    def splitOpsAt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """splitOpsAt :: Int -> SpanOps -> (SpanOps, SpanOps) -- the first columns, and the rest"""  #44 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        if TYPE_CHECKING:  #44 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #44 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
        if not _coconut_match_check_1:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_set_name_ops = _coconut_sentinel  #47 (line in Coconut source)
                ops = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ops" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #47 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ops")  #47 (line in Coconut source)
                    _coconut_match_set_name_ops = _coconut_match_temp_6  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_1 = True  #47 (line in Coconut source)
            if _coconut_match_check_1:  #47 (line in Coconut source)
                ops = _coconut_match_set_name_ops  #47 (line in Coconut source)

                return ((), ops)  #47 (line in Coconut source)

        if not _coconut_match_check_1:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
            if _coconut_match_args_len == 2:  #48 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #48 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 0):  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_1 = True  #48 (line in Coconut source)
            if _coconut_match_check_1:  #48 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #48 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def splitOpsAt:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #48 (line in Coconut source)

                return ((), ())  #48 (line in Coconut source)

        if not _coconut_match_check_1:  #49 (line in Coconut source)
            if not TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 2 else -1  #49 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                if _coconut_match_args_len == 2:  #49 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #49 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) >= 1):  #49 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #49 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, RowEnd):  #49 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is RowEnd and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, RowEnd, 'RowEnd', 1)  #49 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #49 (line in Coconut source)
                                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                    _coconut_match_check_1 = True  #49 (line in Coconut source)
                if _coconut_match_check_1:  #49 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #49 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def splitOpsAt:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #49 (line in Coconut source)

                    return _coconut_tail_call_of(error)("cannot split ops containing a row end")  #49 (line in Coconut source)

        if not _coconut_match_check_1:  #50 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                    _coconut_match_set_name_columns = _coconut_sentinel  #50 (line in Coconut source)
                    _coconut_match_set_name_op = _coconut_sentinel  #50 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #50 (line in Coconut source)
                    columns = _coconut_sentinel  #50 (line in Coconut source)
                    op = _coconut_sentinel  #50 (line in Coconut source)
                    rest = _coconut_sentinel  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("columns" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                    _coconut_match_set_name_columns = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #50 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) >= 1):  #50 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_11[0]  #50 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.tuple(_coconut_match_temp_11)[1:]  #50 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_1 = True  #50 (line in Coconut source)
                if _coconut_match_check_1:  #50 (line in Coconut source)
                    columns = _coconut_match_set_name_columns  #50 (line in Coconut source)
                    op = _coconut_match_set_name_op  #50 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #50 (line in Coconut source)
                    if _width(op) <= columns:  #50 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #50 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def splitOpsAt:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)

                        _coconut_where_first_0, _coconut_where_last_0 = splitOpsAt(columns - _width(op), rest)  #51 (line in Coconut source)
                        return ((op, *_coconut_where_first_0), _coconut_where_last_0)  #50 (line in Coconut source)

                    else:  #50 (line in Coconut source)
                        _coconut_match_check_1 = False  #50 (line in Coconut source)

        if not _coconut_match_check_1:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
                _coconut_match_set_name_columns = _coconut_sentinel  #52 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #52 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #52 (line in Coconut source)
                columns = _coconut_sentinel  #52 (line in Coconut source)
                width = _coconut_sentinel  #52 (line in Coconut source)
                rest = _coconut_sentinel  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("columns" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_columns = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #52 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #52 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13[0]  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Skip):  #52 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Skip and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Skip, 'Skip', 1)  #52 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.tuple(_coconut_match_temp_13)[1:]  #52 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #52 (line in Coconut source)
                            _coconut_match_set_name_width = _coconut_match_temp_15[0]  #52 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_16  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                columns = _coconut_match_set_name_columns  #52 (line in Coconut source)
                width = _coconut_match_set_name_width  #52 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #52 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #52 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def splitOpsAt:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #52 (line in Coconut source)

                return ((Skip(columns),), (Skip(width - columns), *rest))  #52 (line in Coconut source)

        if not _coconut_match_check_1:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                _coconut_match_set_name_columns = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #53 (line in Coconut source)
                columns = _coconut_sentinel  #53 (line in Coconut source)
                attr = _coconut_sentinel  #53 (line in Coconut source)
                width = _coconut_sentinel  #53 (line in Coconut source)
                text = _coconut_sentinel  #53 (line in Coconut source)
                rest = _coconut_sentinel  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("columns" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                _coconut_match_set_name_columns = _coconut_match_args[0]  #53 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #53 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) >= 1):  #53 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17[0]  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, TextSpan):  #53 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is TextSpan and _coconut.len(_coconut_match_temp_18) == 4 else _coconut_match_data_fields(_coconut_match_temp_18, TextSpan, 'TextSpan', 4)  #53 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.tuple(_coconut_match_temp_17)[1:]  #53 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #53 (line in Coconut source)
                            _coconut_match_set_name_attr = _coconut_match_temp_19[0]  #53 (line in Coconut source)
                            _coconut_match_set_name_width = _coconut_match_temp_19[1]  #53 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_19[3]  #53 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_20  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                columns = _coconut_match_set_name_columns  #53 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #53 (line in Coconut source)
                width = _coconut_match_set_name_width  #53 (line in Coconut source)
                text = _coconut_match_set_name_text  #53 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #53 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #53 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def splitOpsAt:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)

                before = clipText(text, 0, columns)  #54 (line in Coconut source)
                after = clipText(text, columns, width - columns)  #55 (line in Coconut source)
                return (  #56 (line in Coconut source)
                    (TextSpan(attr, columns, len(before), before),),  #57 (line in Coconut source)
                    (TextSpan(attr, width - columns, len(after), after), *rest))  #58 (line in Coconut source)



        if _coconut_match_check_1 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def splitOpsAt:', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




def dropOps(columns: int, ops: SpanOps) -> SpanOps:  #62 (line in Coconut source)
    """dropOps :: Int -> SpanOps -> SpanOps"""  #63 (line in Coconut source)
    return splitOpsAt(columns, ops)[1]  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropOps)  #62 (line in Coconut source)


def displayOpsRows(ops: DisplayOps) -> int:  #67 (line in Coconut source)
    """displayOpsRows :: DisplayOps -> Int"""  #68 (line in Coconut source)
    return len(ops)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayOpsRows)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def displayOpsColumns(ops: DisplayOps) -> int:  #72 (line in Coconut source)
    """displayOpsColumns :: DisplayOps -> Int"""  #73 (line in Coconut source)
    if ops:  #74 (line in Coconut source)
        return _coconut_tail_call_of(spanOpsAffectedColumns)(ops[0])  #74 (line in Coconut source)
    return 0  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayOpsColumns)  #72 (line in Coconut source)


def affectedRegion(ops: DisplayOps) -> (_coconut.typing.Tuple[int, int]):  #77 (line in Coconut source)
    """affectedRegion :: DisplayOps -> DisplayRegion"""  #78 (line in Coconut source)
    return (displayOpsColumns(ops), displayOpsRows(ops))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(affectedRegion)  #77 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def spanOpHasWidth(op: SpanOp) -> Maybe[(_coconut.typing.Tuple[int, int])]:  #82 (line in Coconut source)
        """spanOpHasWidth :: SpanOp -> Maybe (Int, Int) -- how many characters it has, and columns"""  #82 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('0 op', {"op": 'SpanOp', "return": 'Maybe[(_coconut.typing.Tuple[int, int])]'})  #83 (line in Coconut source)
    def spanOpHasWidth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """spanOpHasWidth :: SpanOp -> Maybe (Int, Int) -- how many characters it has, and columns"""  #82 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        if TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #82 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        if not _coconut_match_check_2:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #85 (line in Coconut source)
                _coconut_match_set_name_chars = _coconut_sentinel  #85 (line in Coconut source)
                width = _coconut_sentinel  #85 (line in Coconut source)
                chars = _coconut_sentinel  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, TextSpan):  #85 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is TextSpan and _coconut.len(_coconut_match_temp_21) == 4 else _coconut_match_data_fields(_coconut_match_temp_21, TextSpan, 'TextSpan', 4)  #85 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_22[1]  #85 (line in Coconut source)
                        _coconut_match_set_name_chars = _coconut_match_temp_22[2]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_2 = True  #85 (line in Coconut source)
            if _coconut_match_check_2:  #85 (line in Coconut source)
                width = _coconut_match_set_name_width  #85 (line in Coconut source)
                chars = _coconut_match_set_name_chars  #85 (line in Coconut source)

                return _coconut_tail_call_of(Just)((chars, width))  #85 (line in Coconut source)

        if not _coconut_match_check_2:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_sentinel  #86 (line in Coconut source)
                op = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #86 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_23  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_2 = True  #86 (line in Coconut source)
            if _coconut_match_check_2:  #86 (line in Coconut source)
                op = _coconut_match_set_name_op  #86 (line in Coconut source)

                return _coconut_tail_call_of(Just)((_width(op), _width(op)))  #86 (line in Coconut source)



        if _coconut_match_check_2 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def spanOpHasWidth:', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def columnsToCharOffset(at: int, op: SpanOp) -> int:  #89 (line in Coconut source)
        """columnsToCharOffset :: Int -> SpanOp -> Int -- the column that a character is in"""  #89 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('2 at, op', {"at": 'int', "op": 'SpanOp', "return": 'int'})  #90 (line in Coconut source)
    def columnsToCharOffset(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        """columnsToCharOffset :: Int -> SpanOp -> Int -- the column that a character is in"""  #89 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        if TYPE_CHECKING:  #89 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #89 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        if not _coconut_match_check_3:  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_sentinel  #92 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #92 (line in Coconut source)
                at = _coconut_sentinel  #92 (line in Coconut source)
                text = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("at" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, TextSpan):  #92 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is TextSpan and _coconut.len(_coconut_match_temp_24) == 4 else _coconut_match_data_fields(_coconut_match_temp_24, TextSpan, 'TextSpan', 4)  #92 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_25[3]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_3 = True  #92 (line in Coconut source)
            if _coconut_match_check_3:  #92 (line in Coconut source)
                at = _coconut_match_set_name_at  #92 (line in Coconut source)
                text = _coconut_match_set_name_text  #92 (line in Coconut source)

                return _coconut_tail_call_of(wcswidth)(text[:at])  #92 (line in Coconut source)

        if not _coconut_match_check_3:  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_sentinel  #93 (line in Coconut source)
                at = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("at" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[0]  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_3 = True  #93 (line in Coconut source)
            if _coconut_match_check_3:  #93 (line in Coconut source)
                at = _coconut_match_set_name_at  #93 (line in Coconut source)

                return at  #93 (line in Coconut source)



        if _coconut_match_check_3 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def columnsToCharOffset:', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)




__all__ = [  #96 (line in Coconut source)
    "SpanOp",  #97 (line in Coconut source)
    "spanOpsAffectedColumns",  #98 (line in Coconut source)
    "splitOpsAt",  #99 (line in Coconut source)
    "dropOps",  #100 (line in Coconut source)
    "displayOpsRows",  #101 (line in Coconut source)
    "displayOpsColumns",  #102 (line in Coconut source)
    "affectedRegion",  #103 (line in Coconut source)
    "spanOpHasWidth",  #104 (line in Coconut source)
    "columnsToCharOffset",  #105 (line in Coconut source)
    "SpanOps",  #106 (line in Coconut source)
    "DisplayOps",  #107 (line in Coconut source)
    "TextSpan",  #108 (line in Coconut source)
    "Skip",  #109 (line in Coconut source)
    "RowEnd"]  #110 (line in Coconut source)
