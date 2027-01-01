#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x72944b04

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Graphics/Vty/Span.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Span: lines of the screen, as runs of text that all look the
same and holes between them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if not TYPE_CHECKING: _coconut_union_SpanOp = _coconut.class_named(_coconut_py_str('SpanOp'))(_coconut_union_SpanOp)  #14 (line in Coconut source)
class TextSpan(_coconut_union_SpanOp, _coconut.NamedTuple("TextSpan", [("textSpanAttr", 'Attr'), ("textSpanOutputWidth", 'int'), ("textSpanCharWidth", 'int'), ("textSpanText", 'str')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('textSpanAttr', 'textSpanOutputWidth', 'textSpanCharWidth', 'textSpanText')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        textSpanAttr: Attr  #21 (line in Coconut source)
        textSpanOutputWidth: int  #21 (line in Coconut source)
        textSpanCharWidth: int  #21 (line in Coconut source)
        textSpanText: str  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (textSpanAttr, textSpanOutputWidth, textSpanCharWidth, textSpanText,) = _coconut.data_field_getters(4)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('textSpanAttr', 'textSpanOutputWidth', 'textSpanCharWidth', 'textSpanText'))  #21 (line in Coconut source)

class Skip(_coconut_union_SpanOp, _coconut.NamedTuple("Skip", [("width", 'int')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('width',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        width: int  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #28 (line in Coconut source)
class RowEnd(_coconut_union_SpanOp, _coconut.NamedTuple("RowEnd", [("width", 'int')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('width',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        width: int  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #29 (line in Coconut source)


#: type SpanOps = Vector SpanOp
if TYPE_CHECKING:  #14 (line in Coconut source)
    SpanOp: _coconut.typing.TypeAlias = TextSpan | Skip | RowEnd  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_SpanOp.__union_variants__ = (TextSpan, Skip, RowEnd)  #14 (line in Coconut source)
    _coconut_union_SpanOp.__union__ = _coconut_union_SpanOp  #14 (line in Coconut source)
    SpanOp = _coconut_union_SpanOp  #14 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    SpanOps = _coconut.TypeAliasType("SpanOps", 'T.Tuple[SpanOp, ...]')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    SpanOps = _coconut_type_alias('SpanOps', 'T.Tuple[SpanOp, ...]', _coconut.globals())  #33 (line in Coconut source)


#: type DisplayOps = Vector SpanOps
if TYPE_CHECKING:  #36 (line in Coconut source)
    DisplayOps = _coconut.TypeAliasType("DisplayOps", 'T.Tuple[SpanOps, ...]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    DisplayOps = _coconut_type_alias('DisplayOps', 'T.Tuple[SpanOps, ...]', _coconut.globals())  #36 (line in Coconut source)



if TYPE_CHECKING:  #39 (line in Coconut source)
    def _width(op: SpanOp) -> int:  #39 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #39 (line in Coconut source)
            if _coconut.isinstance(op, TextSpan) or _coconut.isinstance(op, Skip) or _coconut.isinstance(op, RowEnd):  #39 (line in Coconut source)
                pass  #39 (line in Coconut source)
            else:  #39 (line in Coconut source)
                _coconut.match_must_be_total(op)  #39 (line in Coconut source)
        if _coconut.isinstance(op, TextSpan):  #41 (line in Coconut source)
            _coconut_case_width_0 = op.textSpanOutputWidth  #41 (line in Coconut source)
            return _coconut_case_width_0  #41 (line in Coconut source)
        if _coconut.isinstance(op, Skip):  #42 (line in Coconut source)
            _coconut_case_width_1 = op.width  #42 (line in Coconut source)
            return _coconut_case_width_1  #42 (line in Coconut source)
        if _coconut.isinstance(op, RowEnd):  #43 (line in Coconut source)
            _coconut_case_width_2 = op.width  #43 (line in Coconut source)
            return _coconut_case_width_2  #43 (line in Coconut source)


        raise _coconut.NotImplementedError  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    @_coconut_match_params('1 op', {"op": 'SpanOp', "return": 'int'})  #39 (line in Coconut source)
    def _width(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TextSpan):  #41 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TextSpan and _coconut.len(_coconut_match_temp_0) == 4 else _coconut_match_data_fields(_coconut_match_temp_0, TextSpan, 'TextSpan', 4)  #41 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_1[1]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                width = _coconut_match_set_name_width  #41 (line in Coconut source)

                return width  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #42 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Skip):  #42 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Skip and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Skip, 'Skip', 1)  #42 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #42 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_3[0]  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                width = _coconut_match_set_name_width  #42 (line in Coconut source)

                return width  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, RowEnd):  #43 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is RowEnd and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, RowEnd, 'RowEnd', 1)  #43 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #43 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_5[0]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                width = _coconut_match_set_name_width  #43 (line in Coconut source)

                return width  #43 (line in Coconut source)



        if _coconut_match_check_0 is False:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _width', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




def spanOpsAffectedColumns(ops: SpanOps) -> int:  #46 (line in Coconut source)
    """spanOpsAffectedColumns :: SpanOps -> Int -- how wide a line is"""  #47 (line in Coconut source)
    return sum(map(_width, ops))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanOpsAffectedColumns)  #46 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def splitOpsAt(columns: int, ops: SpanOps) -> (_coconut.typing.Tuple[SpanOps, SpanOps]):  #51 (line in Coconut source)
        """splitOpsAt :: Int -> SpanOps -> (SpanOps, SpanOps) -- the first columns, and the rest"""  #51 (line in Coconut source)

        if columns == 0:  #54 (line in Coconut source)
            return ((), ops)  #54 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ops,)))  #55 (line in Coconut source)
        if _coconut.isinstance(ops, _coconut.abc.Sequence) and not _coconut.isinstance(ops, (_coconut.str, _coconut.bytes)) and _coconut.len(ops) == 0:  #55 (line in Coconut source)
            return ((), ())  #55 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ops,)))  #56 (line in Coconut source)
        if _coconut.isinstance(ops, _coconut.abc.Sequence) and not _coconut.isinstance(ops, (_coconut.str, _coconut.bytes)) and _coconut.len(ops) >= 1 and _coconut.bool():  #56 (line in Coconut source)
            _coconut_case_item_0 = ops[0]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, RowEnd)  #56 (line in Coconut source)
            return error("cannot split ops containing a row end")  #56 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ops,)))  #57 (line in Coconut source)
        _coconut_case_item_1 = ops  #57 (line in Coconut source)
        if _coconut.bool():  #57 (line in Coconut source)
            op = _coconut_sentinel  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #57 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #57 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.tuple(_coconut_case_item_1)[1:]  #57 (line in Coconut source)
            if _width(op) <= columns:  #57 (line in Coconut source)
                _coconut_where_first_0, _coconut_where_last_0 = splitOpsAt(columns - _width(op), _coconut_case_rest_0)  #58 (line in Coconut source)
                return ((op, *_coconut_where_first_0), _coconut_where_last_0)  #57 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((ops,)))  #59 (line in Coconut source)
        if _coconut.isinstance(ops, _coconut.abc.Sequence) and not _coconut.isinstance(ops, (_coconut.str, _coconut.bytes)) and _coconut.len(ops) >= 1 and _coconut.bool():  #59 (line in Coconut source)
            _coconut_case_item_2 = ops[0]  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Skip)  #60 (line in Coconut source)
            _coconut_case_width_3 = _coconut_case_item_2.width  #60 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.tuple(ops)[1:]  #60 (line in Coconut source)
            return ((Skip(columns),), (Skip(_coconut_case_width_3 - columns), *_coconut_case_rest_1))  #60 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ops,)))  #62 (line in Coconut source)
        if _coconut.isinstance(ops, _coconut.abc.Sequence) and not _coconut.isinstance(ops, (_coconut.str, _coconut.bytes)) and _coconut.len(ops) >= 1 and _coconut.bool():  #62 (line in Coconut source)
            attr = _coconut_sentinel  #62 (line in Coconut source)
            _coconut_case_item_3 = ops[0]  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, TextSpan)  #62 (line in Coconut source)
            _coconut_case_width_4 = _coconut_case_item_3.textSpanOutputWidth  #62 (line in Coconut source)
            text = _coconut_case_item_3.textSpanText  #62 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.tuple(ops)[1:]  #62 (line in Coconut source)
            before = clipText(text, 0, columns)  #63 (line in Coconut source)
            after = clipText(text, columns, _coconut_case_width_4 - columns)  #64 (line in Coconut source)
            return (  #65 (line in Coconut source)
                (TextSpan(attr, columns, len(before), before),),  #66 (line in Coconut source)
                (TextSpan(attr, _coconut_case_width_4 - columns, len(after), after), *_coconut_case_rest_2))  #67 (line in Coconut source)


        raise _coconut.NotImplementedError  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('0 columns, ops', {"columns": 'int', "ops": 'SpanOps', "return": '(_coconut.typing.Tuple[SpanOps, SpanOps])'})  #51 (line in Coconut source)
    def splitOpsAt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """splitOpsAt :: Int -> SpanOps -> (SpanOps, SpanOps) -- the first columns, and the rest"""  #51 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_1:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ops" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #54 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ops")  #54 (line in Coconut source)
                    _coconut_match_set_name_ops = _coconut_match_temp_6  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_1 = True  #54 (line in Coconut source)
            if _coconut_match_check_1:  #54 (line in Coconut source)
                ops = _coconut_match_set_name_ops  #54 (line in Coconut source)

                return ((), ops)  #54 (line in Coconut source)

        if not _coconut_match_check_1:  #55 (line in Coconut source)
            if not TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #55 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #55 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 0):  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_1 = True  #55 (line in Coconut source)
                if _coconut_match_check_1:  #55 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #55 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)

                    return ((), ())  #55 (line in Coconut source)

        if not _coconut_match_check_1:  #56 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #56 (line in Coconut source)
                if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #56 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) >= 1):  #56 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #56 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, RowEnd):  #56 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is RowEnd and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, RowEnd, 'RowEnd', 1)  #56 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #56 (line in Coconut source)
                                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                    _coconut_match_check_1 = True  #56 (line in Coconut source)
                if _coconut_match_check_1:  #56 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #56 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (RowEnd(_),) + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)

                    return _coconut_tail_call_of(error)("cannot split ops containing a row end")  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("columns" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                    _coconut_match_set_name_columns = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #57 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) >= 1):  #57 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_11[0]  #57 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.tuple(_coconut_match_temp_11)[1:]  #57 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_1 = True  #57 (line in Coconut source)
                if _coconut_match_check_1:  #57 (line in Coconut source)
                    columns = _coconut_match_set_name_columns  #57 (line in Coconut source)
                    op = _coconut_match_set_name_op  #57 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #57 (line in Coconut source)
                    if _width(op) <= columns:  #57 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #57 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(columns, (op,) + rest if _width(op) <= columns)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)

                        _coconut_where_first_0, _coconut_where_last_0 = splitOpsAt(columns - _width(op), rest)  #58 (line in Coconut source)
                        return ((op, *_coconut_where_first_0), _coconut_where_last_0)  #57 (line in Coconut source)

                    else:  #57 (line in Coconut source)
                        _coconut_match_check_1 = False  #57 (line in Coconut source)
                        if not TYPE_CHECKING:  #57 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #57 (line in Coconut source)

        if not _coconut_match_check_1:  #59 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #59 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("columns" not in _coconut_match_kwargs):  #59 (line in Coconut source)
                    _coconut_match_set_name_columns = _coconut_match_args[0]  #59 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #59 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #59 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #59 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Skip):  #59 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Skip and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Skip, 'Skip', 1)  #59 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut.tuple(_coconut_match_temp_13)[1:]  #59 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #59 (line in Coconut source)
                                _coconut_match_set_name_width = _coconut_match_temp_15[0]  #59 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_16  #59 (line in Coconut source)
                                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                    _coconut_match_check_1 = True  #59 (line in Coconut source)
                if _coconut_match_check_1:  #59 (line in Coconut source)
                    columns = _coconut_match_set_name_columns  #59 (line in Coconut source)
                    width = _coconut_match_set_name_width  #59 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #59 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #59 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(columns, (Skip(width),) + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #59 (line in Coconut source)

                    return ((Skip(columns),), (Skip(width - columns), *rest))  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("columns" not in _coconut_match_kwargs):  #62 (line in Coconut source)
                    _coconut_match_set_name_columns = _coconut_match_args[0]  #62 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #62 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) >= 1):  #62 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #62 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, TextSpan):  #62 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is TextSpan and _coconut.len(_coconut_match_temp_18) == 4 else _coconut_match_data_fields(_coconut_match_temp_18, TextSpan, 'TextSpan', 4)  #62 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut.tuple(_coconut_match_temp_17)[1:]  #62 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #62 (line in Coconut source)
                                _coconut_match_set_name_attr = _coconut_match_temp_19[0]  #62 (line in Coconut source)
                                _coconut_match_set_name_width = _coconut_match_temp_19[1]  #62 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_19[3]  #62 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_20  #62 (line in Coconut source)
                                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                    _coconut_match_check_1 = True  #62 (line in Coconut source)
                if _coconut_match_check_1:  #62 (line in Coconut source)
                    columns = _coconut_match_set_name_columns  #62 (line in Coconut source)
                    attr = _coconut_match_set_name_attr  #62 (line in Coconut source)
                    width = _coconut_match_set_name_width  #62 (line in Coconut source)
                    text = _coconut_match_set_name_text  #62 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #62 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #62 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(columns, (TextSpan(attr, width, _, text),) + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #62 (line in Coconut source)

                    before = clipText(text, 0, columns)  #63 (line in Coconut source)
                    after = clipText(text, columns, width - columns)  #64 (line in Coconut source)
                    return ((TextSpan(attr, columns, len(before), before),),  #66 (line in Coconut source)
                        (TextSpan(attr, width - columns, len(after), after), *rest))  #67 (line in Coconut source)



        if _coconut_match_check_1 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def splitOpsAt', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




def dropOps(columns: int, ops: SpanOps) -> SpanOps:  #71 (line in Coconut source)
    """dropOps :: Int -> SpanOps -> SpanOps"""  #72 (line in Coconut source)
    return splitOpsAt(columns, ops)[1]  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropOps)  #71 (line in Coconut source)


def displayOpsRows(ops: DisplayOps) -> int:  #76 (line in Coconut source)
    """displayOpsRows :: DisplayOps -> Int"""  #77 (line in Coconut source)
    return len(ops)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayOpsRows)  #76 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def displayOpsColumns(ops: DisplayOps) -> int:  #81 (line in Coconut source)
    """displayOpsColumns :: DisplayOps -> Int"""  #82 (line in Coconut source)
    if ops:  #83 (line in Coconut source)
        return _coconut_tail_call_of(spanOpsAffectedColumns)(ops[0])  #83 (line in Coconut source)
    return 0  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayOpsColumns)  #81 (line in Coconut source)


def affectedRegion(ops: DisplayOps) -> (_coconut.typing.Tuple[int, int]):  #86 (line in Coconut source)
    """affectedRegion :: DisplayOps -> DisplayRegion"""  #87 (line in Coconut source)
    return (displayOpsColumns(ops), displayOpsRows(ops))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(affectedRegion)  #86 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def spanOpHasWidth(op: SpanOp) -> Maybe[(_coconut.typing.Tuple[int, int])]:  #91 (line in Coconut source)
        """spanOpHasWidth :: SpanOp -> Maybe (Int, Int) -- how many characters it has, and columns"""  #91 (line in Coconut source)

        if _coconut.isinstance(op, TextSpan):  #94 (line in Coconut source)
            width = op.textSpanOutputWidth  #94 (line in Coconut source)
            chars = op.textSpanCharWidth  #94 (line in Coconut source)
            return Just((chars, width))  #94 (line in Coconut source)
        return Just((_width(op), _width(op)))  #95 (line in Coconut source)


else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_match_params('0 op', {"op": 'SpanOp', "return": 'Maybe[(_coconut.typing.Tuple[int, int])]'})  #91 (line in Coconut source)
    def spanOpHasWidth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """spanOpHasWidth :: SpanOp -> Maybe (Int, Int) -- how many characters it has, and columns"""  #91 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        if not _coconut_match_check_2:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, TextSpan):  #94 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is TextSpan and _coconut.len(_coconut_match_temp_21) == 4 else _coconut_match_data_fields(_coconut_match_temp_21, TextSpan, 'TextSpan', 4)  #94 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_22[1]  #94 (line in Coconut source)
                        _coconut_match_set_name_chars = _coconut_match_temp_22[2]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_2 = True  #94 (line in Coconut source)
            if _coconut_match_check_2:  #94 (line in Coconut source)
                width = _coconut_match_set_name_width  #94 (line in Coconut source)
                chars = _coconut_match_set_name_chars  #94 (line in Coconut source)

                return _coconut_tail_call_of(Just)((chars, width))  #94 (line in Coconut source)

        if not _coconut_match_check_2:  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #95 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_23  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_2 = True  #95 (line in Coconut source)
            if _coconut_match_check_2:  #95 (line in Coconut source)
                op = _coconut_match_set_name_op  #95 (line in Coconut source)

                return _coconut_tail_call_of(Just)((_width(op), _width(op)))  #95 (line in Coconut source)



        if _coconut_match_check_2 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def spanOpHasWidth', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)




if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def columnsToCharOffset(at: int, op: SpanOp) -> int:  #98 (line in Coconut source)
        """columnsToCharOffset :: Int -> SpanOp -> Int -- the column that a character is in"""  #98 (line in Coconut source)

        if _coconut.isinstance(op, TextSpan):  #101 (line in Coconut source)
            text = op.textSpanText  #101 (line in Coconut source)
            return wcswidth(text[:at])  #101 (line in Coconut source)
        return at  #102 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('2 at, op', {"at": 'int', "op": 'SpanOp', "return": 'int'})  #98 (line in Coconut source)
    def columnsToCharOffset(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """columnsToCharOffset :: Int -> SpanOp -> Int -- the column that a character is in"""  #98 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_3:  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("at" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, TextSpan):  #101 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is TextSpan and _coconut.len(_coconut_match_temp_24) == 4 else _coconut_match_data_fields(_coconut_match_temp_24, TextSpan, 'TextSpan', 4)  #101 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_25[3]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_3 = True  #101 (line in Coconut source)
            if _coconut_match_check_3:  #101 (line in Coconut source)
                at = _coconut_match_set_name_at  #101 (line in Coconut source)
                text = _coconut_match_set_name_text  #101 (line in Coconut source)

                return _coconut_tail_call_of(wcswidth)(text[:at])  #101 (line in Coconut source)

        if not _coconut_match_check_3:  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("at" not in _coconut_match_kwargs):  #102 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[0]  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_3 = True  #102 (line in Coconut source)
            if _coconut_match_check_3:  #102 (line in Coconut source)
                at = _coconut_match_set_name_at  #102 (line in Coconut source)

                return at  #102 (line in Coconut source)



        if _coconut_match_check_3 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def columnsToCharOffset', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




__all__ = [  #105 (line in Coconut source)
    "SpanOp",  #106 (line in Coconut source)
    "spanOpsAffectedColumns",  #107 (line in Coconut source)
    "splitOpsAt",  #108 (line in Coconut source)
    "dropOps",  #109 (line in Coconut source)
    "displayOpsRows",  #110 (line in Coconut source)
    "displayOpsColumns",  #111 (line in Coconut source)
    "affectedRegion",  #112 (line in Coconut source)
    "spanOpHasWidth",  #113 (line in Coconut source)
    "columnsToCharOffset",  #114 (line in Coconut source)
    "SpanOps",  #115 (line in Coconut source)
    "DisplayOps",  #116 (line in Coconut source)
    "TextSpan",  #117 (line in Coconut source)
    "Skip",  #118 (line in Coconut source)
    "RowEnd"]  #119 (line in Coconut source)
