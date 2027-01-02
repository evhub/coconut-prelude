#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc3bfadc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/Console/CmdArgs/Text.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Text (from the cmdargs package): help messages, which
have columns that are lined up, as text or as HTML.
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



import re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Data.List import lines  #9 (line in Coconut source)
from prelude.Data.List import unlines  #9 (line in Coconut source)
from prelude.base.deriving import Eq  #10 (line in Coconut source)
from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)


@deriving(Eq, Ord, Read)  #13 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('TextFormat'))  #14 (line in Coconut source)
class _coconut_union_TextFormat(_coconut.union_base):  #14 (line in Coconut source)
    """
    data TextFormat = HTML | Wrap Int
    -- HTML, or text that's wrapped at a width
    """  #18 (line in Coconut source)

    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HTML], _coconut.typing.Type[Wrap]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TextFormat]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('HTML', 'Wrap')  #14 (line in Coconut source)
class HTML(_coconut_union_TextFormat, _coconut.collections.namedtuple("HTML", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

class Wrap(_coconut_union_TextFormat, _coconut.NamedTuple("Wrap", [("width", 'int')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('width',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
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


#: defaultWrap :: TextFormat
if TYPE_CHECKING:  #14 (line in Coconut source)
    TextFormat: _coconut.typing.TypeAlias = HTML | Wrap  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_TextFormat.__union_variants__ = (HTML, Wrap)  #14 (line in Coconut source)
    _coconut_union_TextFormat.__union__ = _coconut_union_TextFormat  #14 (line in Coconut source)
    TextFormat = _coconut_union_TextFormat  #14 (line in Coconut source)

defaultWrap: TextFormat = Wrap(80)  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)


class _coconut_union_Text(_coconut.union_base):  #28 (line in Coconut source)
    """
    data Text = Line String | Cols [String]
    -- a line of text, or one with columns, whose last one is wrapped in itself
    """  #32 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Line], _coconut.typing.Type[Cols]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Text]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Line', 'Cols')  #28 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Text = _coconut.class_named(_coconut_py_str('Text'))(_coconut_union_Text)  #28 (line in Coconut source)
class Line(_coconut_union_Text, _coconut.NamedTuple("Line", [("text", 'str')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('text',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        text: str  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #34 (line in Coconut source)
class Cols(_coconut_union_Text, _coconut.NamedTuple("Cols", [("columns", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('columns',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        columns: _coconut.typing.Sequence[str]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (columns,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('columns',))  #35 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    Text: _coconut.typing.TypeAlias = Line | Cols  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_Text.__union_variants__ = (Line, Cols)  #28 (line in Coconut source)
    _coconut_union_Text.__union__ = _coconut_union_Text  #28 (line in Coconut source)
    Text = _coconut_union_Text  #28 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def showText(shape: TextFormat, text: _coconut.typing.Sequence[Text]) -> str:  #38 (line in Coconut source)
    """
    showText :: TextFormat -> [Text] -> String
    """  #41 (line in Coconut source)
    _coconut_case_match_to_0 = shape  #42 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
    if TYPE_CHECKING:  #43 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #43 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, HTML):  #43 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, HTML, 'HTML', 0)  #43 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #43 (line in Coconut source)
            _coconut_case_match_check_0 = True  #43 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
        return _coconut_tail_call_of(_show_html)(text)  #43 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #44 (line in Coconut source)
        if TYPE_CHECKING:  #44 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #44 (line in Coconut source)
            _coconut_match_set_name_width = _coconut.unmatched  #44 (line in Coconut source)
            width = _coconut.unmatched  #44 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Wrap):  #44 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Wrap, 'Wrap', 1)  #44 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                _coconut_case_match_check_0 = True  #44 (line in Coconut source)
        if _coconut_case_match_check_0:  #44 (line in Coconut source)
            width = _coconut_match_set_name_width  #44 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #44 (line in Coconut source)
            return _coconut_tail_call_of(_show_wrapped)(width, text)  #44 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #42 (line in Coconut source)
        if TYPE_CHECKING:  #42 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #42 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, HTML) or _coconut.isinstance(_coconut_case_match_to_0, Wrap):  #42 (line in Coconut source)
                _coconut.match_already_handled()  #42 (line in Coconut source)
            else:  #42 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #42 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #42 (line in Coconut source)

    raise _coconut_MatchError('match shape:', _coconut_case_match_to_0)  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showText)  #38 (line in Coconut source)


def _leading_space(s: str) -> (_coconut.typing.Tuple[str, str]):  #47 (line in Coconut source)
    _coconut_where_rest_0 = s.lstrip()  #49 (line in Coconut source)


    return (s[:len(s) - len(_coconut_where_rest_0)], _coconut_where_rest_0)  #48 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leading_space)  #47 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def _show_wrapped(width: int, text: _coconut.typing.Sequence[Text]) -> str:  #52 (line in Coconut source)
    # (rows with as many columns have the same widths)
    widths = {  #54 (line in Coconut source)
        n: [max(_coconut.map(len, column)) for column in zip(*rows)]  #55 (line in Coconut source)
        for n, rows in collectby(  #56 (line in Coconut source)
            len,  #57 (line in Coconut source)
            (row.columns for row in text if (_coconut.isinstance)(row, Cols)),  #58 (line in Coconut source)
            value_func=_coconut.operator.itemgetter((_coconut.slice(None, -1)))  #59 (line in Coconut source)
        ).items()}  #60 (line in Coconut source)

    if TYPE_CHECKING:  #63 (line in Coconut source)
        def shown(row: Text) -> _coconut.typing.Sequence[str]:  #63 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #63 (line in Coconut source)
                if _coconut.isinstance(row, Line) or _coconut.isinstance(row, Cols):  #63 (line in Coconut source)
                    pass  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut.match_must_be_total(row)  #63 (line in Coconut source)
            if _coconut.isinstance(row, Line):  #65 (line in Coconut source)
                _coconut_case_line_0 = row.text  #65 (line in Coconut source)
                _coconut_where_space_0, _coconut_where_rest_1 = _leading_space(_coconut_case_line_0)  #67 (line in Coconut source)
                return [_coconut_where_space_0 + wrapped for wrapped in _wrapped(width - len(_coconut_where_space_0), _coconut_where_rest_1)]  #66 (line in Coconut source)

            if _coconut.isinstance(row, Cols):  #68 (line in Coconut source)
                columns = row.columns  #68 (line in Coconut source)
                _coconut_where_ours_0 = widths[len(columns)]  #73 (line in Coconut source)
                _coconut_where_indent_0 = sum(_coconut_where_ours_0) + len(_leading_space(columns[-1])[0])  #74 (line in Coconut source)
                _coconut_where_first_0, *_coconut_where_more_0 = _wrapped(width - _coconut_where_indent_0, columns[-1])  #75 (line in Coconut source)

                return [  #69 (line in Coconut source)
                    "".join(_coconut.map(str.ljust, columns, _coconut_where_ours_0)) + _coconut_where_first_0,  #70 (line in Coconut source)
                    *((" " * _coconut_where_indent_0 + line) for line in _coconut_where_more_0)]  #71 (line in Coconut source)

            raise _coconut.NotImplementedError  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        @_coconut_match_params('1 row', {"row": 'Text', "return": '_coconut.typing.Sequence[str]'}, closure={"Text": lambda: Text, "_coconut": lambda: _coconut, "str": lambda: str})  #63 (line in Coconut source)
        def shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
            if not _coconut_match_check_0:  #65 (line in Coconut source)
                if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Line):  #65 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Line and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Line, 'Line', 1)  #65 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #65 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_match_temp_3[0]  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)
                    line = _coconut_match_set_name_line  #65 (line in Coconut source)

                    _coconut_where_space_0, _coconut_where_rest_1 = _leading_space(line)  #67 (line in Coconut source)
                    return [_coconut_where_space_0 + wrapped for wrapped in _wrapped(width - len(_coconut_where_space_0), _coconut_where_rest_1)]  #66 (line in Coconut source)


            if not _coconut_match_check_0:  #68 (line in Coconut source)
                if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #68 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Cols):  #68 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Cols and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Cols, 'Cols', 1)  #68 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #68 (line in Coconut source)
                            _coconut_match_set_name_columns = _coconut_match_temp_5[0]  #68 (line in Coconut source)
                            if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    columns = _coconut_match_set_name_columns  #68 (line in Coconut source)

                    _coconut_where_ours_0 = widths[len(columns)]  #73 (line in Coconut source)
                    _coconut_where_indent_0 = sum(_coconut_where_ours_0) + len(_leading_space(columns[-1])[0])  #74 (line in Coconut source)
                    _coconut_where_first_0, *_coconut_where_more_0 = _wrapped(width - _coconut_where_indent_0, columns[-1])  #75 (line in Coconut source)

                    return ["".join(_coconut.map(str.ljust, columns, _coconut_where_ours_0)) + _coconut_where_first_0,  #70 (line in Coconut source)
                        *((" " * _coconut_where_indent_0 + line) for line in _coconut_where_more_0)]  #71 (line in Coconut source)


            if _coconut_match_check_0 is False:  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def shown', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




    return _coconut_tail_call_of((unlines))(  #77 (line in Coconut source)
        (list)(  #81 (line in Coconut source)
        (flatten)(  #80 (line in Coconut source)
        (map)(shown, text))))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_wrapped)  #52 (line in Coconut source)


def _wrapped(width: int, text: str) -> _coconut.typing.Sequence[str]:  #86 (line in Coconut source)
    return [line for s in lines(text) for line in _wrapped_line(width, s)] or ["",]  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #86 (line in Coconut source)


def _wrapped_line(width: int, line: str) -> _coconut.typing.Sequence[str]:  #90 (line in Coconut source)
    # (words, with how much space there is after them)
    _coconut_where_words_0 = [  #93 (line in Coconut source)
        (word, len(space))  #94 (line in Coconut source)
        for word, space in re.findall(r"(\S*)(\s*)", line)  #95 (line in Coconut source)
        if word or space]  #96 (line in Coconut source)
    def _coconut_where_add_0(so_far: T.Any, word: (_coconut.typing.Tuple[str, int])) -> T.Any:  #99 (line in Coconut source)
        before, current = so_far  #100 (line in Coconut source)
        _coconut_case_match_to_1 = current  #101 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #102 (line in Coconut source)
        if _coconut_case_match_to_1 is None:  #102 (line in Coconut source)
            _coconut_case_match_check_1 = True  #102 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #102 (line in Coconut source)
            return (before, word)  #103 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #104 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #104 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  #104 (line in Coconut source)
                _coconut_match_set_name_space = _coconut.unmatched  #104 (line in Coconut source)
                text = _coconut.unmatched  #104 (line in Coconut source)
                space = _coconut.unmatched  #104 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #104 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_case_match_to_1[0]  #104 (line in Coconut source)
                _coconut_match_set_name_space = _coconut_case_match_to_1[1]  #104 (line in Coconut source)
                _coconut_case_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_case_match_check_1:  #104 (line in Coconut source)
                text = _coconut_match_set_name_text  #104 (line in Coconut source)
                space = _coconut_match_set_name_space  #104 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #104 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (text, space)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #104 (line in Coconut source)
                return (  #105 (line in Coconut source)
                    (before, (text + " " * space + word[0], word[1]))  #106 (line in Coconut source)
                    if len(text) + space + len(word[0]) < width  #107 (line in Coconut source)
                    else ((*before, text), word))  #108 (line in Coconut source)


        if _coconut_case_match_check_1 is False:  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #101 (line in Coconut source)
                if _coconut_case_match_to_1 is None or _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) and _coconut.len(_coconut_case_match_to_1) == 2:  #101 (line in Coconut source)
                    _coconut.match_already_handled()  #101 (line in Coconut source)
                else:  #101 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_1, _coconut_case_match_to_1 if not _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #101 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #101 (line in Coconut source)
                assert current is not None  #101 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_add_0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "str": lambda: str, "int": lambda: int})  #99 (line in Coconut source)


    _coconut_where_done_0, _coconut_where_last_0 = reduce(_coconut_where_add_0, _coconut_where_words_0, ((), None))  #98 (line in Coconut source)

    return [*_coconut_where_done_0, *(() if _coconut_where_last_0 is None else (_coconut_where_last_0[0],))]  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped_line)  #90 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _show_html(text: _coconut.typing.Sequence[Text]) -> str:  #112 (line in Coconut source)
    _coconut_where_most_0 = max([0, *(len(row.columns) for row in text if (_coconut.isinstance)(row, Cols))])  #114 (line in Coconut source)

    if TYPE_CHECKING:  #116 (line in Coconut source)
        def _coconut_where_shown_0(row: Text) -> str:  #116 (line in Coconut source)

            if _coconut.isinstance(row, Line):  #118 (line in Coconut source)
                line = row.text  #118 (line in Coconut source)
                return f"<tr>{_html_cell(_coconut_where_most_0, line)}</tr>"  #118 (line in Coconut source)
            if _coconut.isinstance(row, Cols) and _coconut.isinstance(row.columns, _coconut.abc.Sequence) and not _coconut.isinstance(row.  #119 (line in Coconut source)
                columns, (_coconut.str, _coconut.bytes)) and _coconut.len(row.  #121 (line in Coconut source)
                columns) >= 1 and _coconut.bool():  #122 (line in Coconut source)
                last = row.columns[-1]  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
                columns = _coconut.list(row.columns)[0:-1]  #119 (line in Coconut source)
                return "".join([  #119 (line in Coconut source)
                    "<tr>",  #120 (line in Coconut source)
                    *map(_coconut_partial(_html_cell, 1), columns),  #121 (line in Coconut source)
                    _html_cell(_coconut_where_most_0 - len(columns), last),  #122 (line in Coconut source)
                    "</tr>"])  #123 (line in Coconut source)


            raise _coconut.NotImplementedError  #116 (line in Coconut source)
    else:  #116 (line in Coconut source)
        @_coconut_match_params('1 row', {"row": 'Text', "return": 'str'}, closure={"Text": lambda: Text, "str": lambda: str})  #116 (line in Coconut source)
        def _coconut_where_shown_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #116 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
            if not _coconut_match_check_1:  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #118 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Line):  #118 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Line and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Line, 'Line', 1)  #118 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #118 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_match_temp_7[0]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_1 = True  #118 (line in Coconut source)
                if _coconut_match_check_1:  #118 (line in Coconut source)
                    line = _coconut_match_set_name_line  #118 (line in Coconut source)

                    return f"<tr>{_html_cell(_coconut_where_most_0, line)}</tr>"  #118 (line in Coconut source)

            if not _coconut_match_check_1:  #119 (line in Coconut source)
                if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #119 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Cols):  #119 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Cols and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Cols, 'Cols', 1)  #119 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #119 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #119 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_10) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0)):  #119 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut.list(_coconut_match_temp_10) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_10) is not _coconut.list else _coconut_match_temp_10  #119 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_11) >= 1:  #119 (line in Coconut source)
                                    _coconut_match_set_name_last = _coconut_match_temp_11[-1]  #119 (line in Coconut source)
                                    _coconut_match_temp_12 = _coconut_match_temp_11[:-1]  #119 (line in Coconut source)
                                    _coconut_match_set_name_columns = _coconut_match_temp_12  #119 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                        _coconut_match_check_1 = True  #119 (line in Coconut source)
                if _coconut_match_check_1:  #119 (line in Coconut source)
                    last = _coconut_match_set_name_last  #119 (line in Coconut source)
                    columns = _coconut_match_set_name_columns  #119 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types))):  #119 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Cols([*columns, last]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)

                    return "".join([  #119 (line in Coconut source)
                        "<tr>",  #120 (line in Coconut source)
                        *map(_coconut_partial(_html_cell, 1), columns),  #121 (line in Coconut source)
                        _html_cell(_coconut_where_most_0 - len(columns), last),  #122 (line in Coconut source)
                        "</tr>"])  #123 (line in Coconut source)



            if _coconut_match_check_1 is False:  #116 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def shown', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




    return _coconut_tail_call_of(unlines)(["<table class='cmdargs'>", *map(_coconut_where_shown_0, text), "</table>"])  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_html)  #112 (line in Coconut source)


def _html_cell(columns: int, s: str) -> str:  #127 (line in Coconut source)
    _coconut_where_space_1, _coconut_where_text_0 = _leading_space(s)  #129 (line in Coconut source)
    _coconut_where_styles_0 = [  #130 (line in Coconut source)
        *([f"padding-left:{len(_coconut_where_space_1)}ex;",] if _coconut_where_space_1 else []),  #131 (line in Coconut source)
        *(["white-space:nowrap;",] if _coconut_where_text_0.startswith("-") else [])]  #132 (line in Coconut source)
    _coconut_where_span_0 = "" if columns == 1 else f" colspan='{columns}'"  #134 (line in Coconut source)
    _coconut_where_style_0 = f" style='{' '.join(_coconut_where_styles_0)}'" if _coconut_where_styles_0 else ""  #135 (line in Coconut source)
    # (as in Haskell, where an empty cell isn't closed)
    _coconut_where_contents_0 = "".join(map(_escaped, _coconut_where_text_0)) + "</td>" if _coconut_where_text_0 else "&nbsp;"  #137 (line in Coconut source)


    return f"<td{_coconut_where_span_0}{_coconut_where_style_0}>{_coconut_where_contents_0}"  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_cell)  #127 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _escaped(char: str) -> str:  #140 (line in Coconut source)
    return _coconut_tail_call_of({"&": "&amp;", ">": "&gt;", "<": "&lt;", "\n": "<br />"}.get)(char, char)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #140 (line in Coconut source)


__all__ = [  #144 (line in Coconut source)
    "TextFormat",  #145 (line in Coconut source)
    "HTML",  #146 (line in Coconut source)
    "Wrap",  #147 (line in Coconut source)
    "defaultWrap",  #148 (line in Coconut source)
    "Text",  #149 (line in Coconut source)
    "Line",  #150 (line in Coconut source)
    "Cols",  #151 (line in Coconut source)
    "showText"]  #152 (line in Coconut source)
