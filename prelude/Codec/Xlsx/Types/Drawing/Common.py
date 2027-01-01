#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x123c3c6e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Codec/Xlsx/Types/Drawing/Common.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Types.Drawing.Common (the xlsx package): sizes, places, text, lines,
and fills in drawings.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Codec.Xlsx.Types.Internal import NONE  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Attribute  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Child  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Codes  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Content  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Each  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Element  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Invalid  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Part  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import attributes_of  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import child  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import children  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import elements_of  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import fields_in  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import in_element  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import is_named  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import in_element_or  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import tag  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import understood  #9 (line in Coconut source)

#: newtype Angle = Angle Int
if TYPE_CHECKING:  #32 (line in Coconut source)
    Angle = _coconut.TypeAliasType("Angle", 'int')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    Angle = _coconut_type_alias('Angle', 'int', _coconut.globals())  #32 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    TextVertOverflow = _coconut.TypeAliasType("TextVertOverflow", 'T.Literal["overflow", "ellipsis", "clip"]')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    TextVertOverflow = _coconut_type_alias('TextVertOverflow', 'T.Literal["overflow", "ellipsis", "clip"]', _coconut.globals())  #34 (line in Coconut source)

#: data TextVertical = TextVerticalHorz | TextVertical | TextVertical270 | ...
if TYPE_CHECKING:  #36 (line in Coconut source)
    TextVertical = _coconut.TypeAliasType("TextVertical", 'T.Literal["horz", "vert", "vert270", "wordArtVert", "eaVert", "mongolianVert", "wordArtVertRtl"]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    TextVertical = _coconut_type_alias('TextVertical', 'T.Literal["horz", "vert", "vert270", "wordArtVert", "eaVert", "mongolianVert", "wordArtVertRtl"]', _coconut.globals())  #36 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    TextWrap = _coconut.TypeAliasType("TextWrap", 'T.Literal["none", "square"]')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    TextWrap = _coconut_type_alias('TextWrap', 'T.Literal["none", "square"]', _coconut.globals())  #39 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    TextAnchoring = _coconut.TypeAliasType("TextAnchoring", 'T.Annotated[T.Literal["top", "center", "bottom", "justified", "distributed"], Codes({"top": "t", "center": "ctr", "bottom": "b", "justified": "just", "distributed": "dist"}),]')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    TextAnchoring = _coconut_type_alias('TextAnchoring', 'T.Annotated[T.Literal["top", "center", "bottom", "justified", "distributed"], Codes({"top": "t", "center": "ctr", "bottom": "b", "justified": "just", "distributed": "dist"}),]', _coconut.globals())  #40 (line in Coconut source)



class TextCharacterProperties(_coconut.NamedTuple("TextCharacterProperties", [("bold", 'bool'), ("italic", 'bool'), ("underline", 'bool')])):  #49 (line in Coconut source)
    """data TextCharacterProperties"""  #54 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('bold', 'italic', 'underline')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        bold: bool  #49 (line in Coconut source)
        italic: bool  #49 (line in Coconut source)
        underline: bool  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bold, italic, underline,) = _coconut.data_field_getters(3)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    def __new__(cls,  #49 (line in Coconut source)
        bold: bool=False,  #50 (line in Coconut source)
        italic: bool=False,  #51 (line in Coconut source)
        underline: bool=False):  #52 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (bold, italic, underline))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #49 (line in Coconut source)
        _field_defaults = {"bold": __new__.__defaults__[0], "italic": __new__.__defaults__[1], "underline": __new__.__defaults__[2]}  #49 (line in Coconut source)

    @_coconut_tco  #56 (line in Coconut source)
    def __toXML__(self, name: str, *_: T.Any) -> str:  #56 (line in Coconut source)
        return _coconut_tail_call_of(tag)(  #56 (line in Coconut source)
            name,  #57 (line in Coconut source)
            {"b": self.bold, "i": self.italic, "u": "sng" if self.underline else "none"})  #58 (line in Coconut source)


    @classmethod  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def __fromXML__(cls, element: Element) -> TextCharacterProperties:  #62 (line in Coconut source)
        return _coconut_tail_call_of(cls)(  #62 (line in Coconut source)
            in_element_or(element, "b", bool, False),  #63 (line in Coconut source)
            in_element_or(element, "i", bool, False),  #64 (line in Coconut source)
            element.get("u", "none") not in ("none", "0", "false"))  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bold', 'italic', 'underline'))  #62 (line in Coconut source)

class TextRun(_coconut.NamedTuple("TextRun", [("text", '_coconut.typing.Union[T.Annotated[str, Content("a:t")]]'), ("charProps", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[TextCharacterProperties], Child("a:rPr")]]')]),  #69 (line in Coconut source)
    Part):  #72 (line in Coconut source)
    """
    data TextRun = RegularRun { .. }
    """  #75 (line in Coconut source)

    # (its properties have to come first)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('text', 'charProps')  #69 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        text: T.Annotated[str, Content("a:t")]  #69 (line in Coconut source)
        charProps: T.Annotated[_coconut.typing.Optional[TextCharacterProperties], Child("a:rPr")]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, charProps,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #69 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #69 (line in Coconut source)
        __iter_getitem__ = None  #69 (line in Coconut source)
    def __new__(cls,  #69 (line in Coconut source)
        text: T.Annotated[str, Content("a:t")],  #70 (line in Coconut source)
        charProps: T.Annotated[_coconut.typing.Optional[TextCharacterProperties], Child("a:rPr")]=None):  #71 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (text, charProps))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #69 (line in Coconut source)
        _field_defaults = {"charProps": __new__.__defaults__[0]}  #69 (line in Coconut source)

    @_coconut_tco  #78 (line in Coconut source)
    def __toXML__(self, name: str, *_: T.Any) -> str:  #78 (line in Coconut source)
        return _coconut_tail_call_of(tag)(name, {}, elements_of(self, ["charProps",]), elements_of(self, ["text",]))  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'charProps'))  #79 (line in Coconut source)

class TextParagraph(_coconut.NamedTuple("TextParagraph", [("runs", '_coconut.typing.Sequence[TextRun]'), ("defCharProps", '_coconut.typing.Optional[TextCharacterProperties]')])):  #82 (line in Coconut source)
    """data TextParagraph"""  #86 (line in Coconut source)

    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('runs', 'defCharProps')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        runs: _coconut.typing.Sequence[TextRun]  #82 (line in Coconut source)
        defCharProps: _coconut.typing.Optional[TextCharacterProperties]  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runs, defCharProps,) = _coconut.data_field_getters(2)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    def __new__(cls,  #82 (line in Coconut source)
        runs: _coconut.typing.Sequence[TextRun]=NONE,  #83 (line in Coconut source)
        defCharProps: _coconut.typing.Optional[TextCharacterProperties]=None):  #84 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (runs, defCharProps))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #82 (line in Coconut source)
        _field_defaults = {"runs": __new__.__defaults__[0], "defCharProps": __new__.__defaults__[1]}  #82 (line in Coconut source)

    @_coconut_tco  #88 (line in Coconut source)
    def __toXML__(self, name: str, *_: T.Any) -> str:  #88 (line in Coconut source)
        return _coconut_tail_call_of(tag)(  #88 (line in Coconut source)
            name, {},  #89 (line in Coconut source)
            "" if self.defCharProps is None  #91 (line in Coconut source)
            else tag("a:pPr", {}, self.defCharProps.__toXML__("a:defRPr")),  #92 (line in Coconut source)
            *[run.__toXML__("a:r") for run in self.runs])  #93 (line in Coconut source)


    @classmethod  #96 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def __fromXML__(cls, element: Element) -> TextParagraph:  #97 (line in Coconut source)
        _coconut_where_found_0 = children(element, "a:pPr", "a:defRPr")  #101 (line in Coconut source)


        return _coconut_tail_call_of(cls)(  #97 (line in Coconut source)
            understood(TextRun.__fromXML__, children(element, "a:r")),  #98 (line in Coconut source)
            TextCharacterProperties.__fromXML__(_coconut_where_found_0[0]) if _coconut_where_found_0 else None)  #99 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runs', 'defCharProps'))  #101 (line in Coconut source)

class TextBody(_coconut.NamedTuple("TextBody", [("paragraphs", '_coconut.typing.Union[T.Annotated[_coconut.typing.Sequence[TextParagraph], Each("a:p")]]'), ("rotation", '_coconut.typing.Union[T.Annotated[Angle, Attribute("rot")]]'), ("spcFirstLastPara", 'bool'), ("vertOverflow", 'TextVertOverflow'), ("vertical", '_coconut.typing.Union[T.Annotated[TextVertical, Attribute("vert")]]'), ("wrap", 'TextWrap'), ("anchor", 'TextAnchoring'), ("anchorCenter", '_coconut.typing.Union[T.Annotated[bool, Attribute("anchorCtr")]]')]),  #104 (line in Coconut source)
    Part):  #113 (line in Coconut source)
    """
    data TextBody
    -- TextBody([TextParagraph([TextRun("Sales")])])
    """  #117 (line in Coconut source)

    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('paragraphs', 'rotation', 'spcFirstLastPara', 'vertOverflow', 'vertical', 'wrap', 'anchor', 'anchorCenter')  #104 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #104 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #104 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        paragraphs: T.Annotated[_coconut.typing.Sequence[TextParagraph], Each("a:p")]  #104 (line in Coconut source)
        rotation: T.Annotated[Angle, Attribute("rot")]  #104 (line in Coconut source)
        spcFirstLastPara: bool  #104 (line in Coconut source)
        vertOverflow: TextVertOverflow  #104 (line in Coconut source)
        vertical: T.Annotated[TextVertical, Attribute("vert")]  #104 (line in Coconut source)
        wrap: TextWrap  #104 (line in Coconut source)
        anchor: TextAnchoring  #104 (line in Coconut source)
        anchorCenter: T.Annotated[bool, Attribute("anchorCtr")]  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paragraphs, rotation, spcFirstLastPara, vertOverflow, vertical, wrap, anchor, anchorCenter,) = _coconut.data_field_getters(8)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #104 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #104 (line in Coconut source)
        __iter_getitem__ = None  #104 (line in Coconut source)
    def __new__(cls,  #104 (line in Coconut source)
        paragraphs: T.Annotated[_coconut.typing.Sequence[TextParagraph], Each("a:p")],  #105 (line in Coconut source)
        rotation: T.Annotated[Angle, Attribute("rot")]=0,  #106 (line in Coconut source)
        spcFirstLastPara: bool=False,  #107 (line in Coconut source)
        vertOverflow: TextVertOverflow="overflow",  #108 (line in Coconut source)
        vertical: T.Annotated[TextVertical, Attribute("vert")]="horz",  #109 (line in Coconut source)
        wrap: TextWrap="square",  #110 (line in Coconut source)
        anchor: TextAnchoring="top",  #111 (line in Coconut source)
        anchorCenter: T.Annotated[bool, Attribute("anchorCtr")]=False):  #112 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (paragraphs, rotation, spcFirstLastPara, vertOverflow, vertical, wrap, anchor, anchorCenter))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6]}  #104 (line in Coconut source)
        _field_defaults = {"rotation": __new__.__defaults__[0], "spcFirstLastPara": __new__.__defaults__[1], "vertOverflow": __new__.__defaults__[2], "vertical": __new__.__defaults__[3], "wrap": __new__.__defaults__[4], "anchor": __new__.__defaults__[5], "anchorCenter": __new__.__defaults__[6]}  #104 (line in Coconut source)

    @_coconut_tco  #119 (line in Coconut source)
    def __toXML__(self, name: str, *_: T.Any) -> str:  #119 (line in Coconut source)
        return _coconut_tail_call_of(tag)(  #119 (line in Coconut source)
            name, {}, tag("a:bodyPr", attributes_of(self)), elements_of(self))  #120 (line in Coconut source)


    @classmethod  #123 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def __fromXML__(cls, element: Element) -> TextBody:  #124 (line in Coconut source)
        return _coconut_tail_call_of(cls)(  #124 (line in Coconut source)
            **fields_in(cls, element, child(element, "a:bodyPr")))  #125 (line in Coconut source)


    # Places and sizes:


    #: data UnitIdentifier = UnitCm | UnitMm | UnitIn | UnitPt | UnitPc | UnitPi

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paragraphs', 'rotation', 'spcFirstLastPara', 'vertOverflow', 'vertical', 'wrap', 'anchor', 'anchorCenter'))  #124 (line in Coconut source)

if TYPE_CHECKING:  #133 (line in Coconut source)
    UnitIdentifier = _coconut.TypeAliasType("UnitIdentifier", 'T.Literal["cm", "mm", "in", "pt", "pc", "pi"]')  # type: _coconut.typing.TypeAlias  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    UnitIdentifier = _coconut_type_alias('UnitIdentifier', 'T.Literal["cm", "mm", "in", "pt", "pc", "pi"]', _coconut.globals())  #133 (line in Coconut source)



class _coconut_union_Coordinate(_coconut.union_base):  #136 (line in Coconut source)
    """
    data Coordinate = UnqCoordinate Int | UniversalMeasure UnitIdentifier Double
    -- a length in EMUs (360000 to a centimeter), or in a unit
    """  #140 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UnqCoordinate], _coconut.typing.Type[UniversalMeasure]], ...]]'  #136 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Coordinate]]'  #136 (line in Coconut source)
    else:  #136 (line in Coconut source)
        _coconut_union_variants = ('UnqCoordinate', 'UniversalMeasure')  #136 (line in Coconut source)

    @_coconut_tco  #144 (line in Coconut source)
    def __toText__(self: Coordinate) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #144 (line in Coconut source)
        return _coconut_tail_call_of(_coordinate_text)(self)  #144 (line in Coconut source)


    @staticmethod  #146 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def __fromText__(s: str) -> Coordinate:  #147 (line in Coconut source)
        return _coconut_tail_call_of(_read_coordinate)(s)  #147 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #136 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Coordinate = _coconut.class_named(_coconut_py_str('Coordinate'))(_coconut_union_Coordinate)  #136 (line in Coconut source)
class UnqCoordinate(_coconut_union_Coordinate, _coconut.NamedTuple("UnqCoordinate", [("emu", 'int')]), _coconut.union_variant):  #141 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ('emu',)  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        emu: int  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (emu,) = _coconut.data_field_getters(1)  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('emu',))  #141 (line in Coconut source)
class UniversalMeasure(_coconut_union_Coordinate, _coconut.NamedTuple("UniversalMeasure", [("unit", 'UnitIdentifier'), ("number", 'float')]), _coconut.union_variant):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('unit', 'number')  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        unit: UnitIdentifier  #142 (line in Coconut source)
        number: float  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unit, number,) = _coconut.data_field_getters(2)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unit', 'number'))  #142 (line in Coconut source)
if TYPE_CHECKING:  #136 (line in Coconut source)
    Coordinate: _coconut.typing.TypeAlias = UnqCoordinate | UniversalMeasure  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    _coconut_union_Coordinate.__union_variants__ = (UnqCoordinate, UniversalMeasure)  #136 (line in Coconut source)
    _coconut_union_Coordinate.__union__ = _coconut_union_Coordinate  #136 (line in Coconut source)
    Coordinate = _coconut_union_Coordinate  #136 (line in Coconut source)

if TYPE_CHECKING:  #150 (line in Coconut source)
    def _coordinate_text(x: Coordinate) -> str:  #150 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #150 (line in Coconut source)
            if _coconut.isinstance(x, UnqCoordinate) or _coconut.isinstance(x, UniversalMeasure):  #150 (line in Coconut source)
                pass  #150 (line in Coconut source)
            else:  #150 (line in Coconut source)
                _coconut.match_must_be_total(x)  #150 (line in Coconut source)
        if _coconut.isinstance(x, UnqCoordinate):  #152 (line in Coconut source)
            n = x.emu  #152 (line in Coconut source)
            return str(n)  #152 (line in Coconut source)
        if _coconut.isinstance(x, UniversalMeasure):  #153 (line in Coconut source)
            unit = x.unit  #153 (line in Coconut source)
            _coconut_case_x_0 = x.number  #153 (line in Coconut source)
            return f"{_coconut_case_x_0}{unit}"  #153 (line in Coconut source)


        raise _coconut.NotImplementedError  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Coordinate', "return": 'str'})  #150 (line in Coconut source)
    def _coordinate_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #150 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #150 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
        if not _coconut_match_check_0:  #152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, UnqCoordinate):  #152 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is UnqCoordinate and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, UnqCoordinate, 'UnqCoordinate', 1)  #152 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)
                n = _coconut_match_set_name_n  #152 (line in Coconut source)

                return str(n)  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, UniversalMeasure):  #153 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is UniversalMeasure and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, UniversalMeasure, 'UniversalMeasure', 2)  #153 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_unit = _coconut_match_temp_3[0]  #153 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[1]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)
                unit = _coconut_match_set_name_unit  #153 (line in Coconut source)
                x = _coconut_match_set_name_x  #153 (line in Coconut source)

                return f"{x}{unit}"  #153 (line in Coconut source)



        if _coconut_match_check_0 is False:  #150 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _coordinate_text', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)




_LENGTH = _re.compile(r"(-?[0-9]+(?:\.[0-9]+)?)(cm|mm|in|pt|pc|pi)?")  #156 (line in Coconut source)


def _read_coordinate(s: str) -> Coordinate:  #159 (line in Coconut source)
    found = _LENGTH.fullmatch(s)  #160 (line in Coconut source)
    if found is None or found[2] is None and "." in s:  #161 (line in Coconut source)
        raise Invalid(f"invalid coordinate {s}")  #162 (line in Coconut source)
    return (  #163 (line in Coconut source)
        UnqCoordinate(int(s))  #164 (line in Coconut source)
        if found[2] is None  #165 (line in Coconut source)
        else UniversalMeasure(T.cast(T.Any, found[2]), float(found[1])))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_coordinate)  #159 (line in Coconut source)


class Point2D(_coconut.NamedTuple("Point2D", [("x", 'Coordinate'), ("y", 'Coordinate')]), Part):  #170 (line in Coconut source)
    """data Point2D"""  #171 (line in Coconut source)


    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('x', 'y')  #170 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        x: Coordinate  #170 (line in Coconut source)
        y: Coordinate  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #170 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #170 (line in Coconut source)
        __iter_getitem__ = None  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #170 (line in Coconut source)

def unqPoint2D(x: int, y: int) -> Point2D:  #174 (line in Coconut source)
    """
    unqPoint2D :: Int -> Int -> Point2D
    """  #177 (line in Coconut source)
    return Point2D(UnqCoordinate(x), UnqCoordinate(y))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unqPoint2D)  #174 (line in Coconut source)


class PositiveSize2D(_coconut.NamedTuple("PositiveSize2D", [("x", '_coconut.typing.Union[T.Annotated[int, Attribute("cx")]]'), ("y", '_coconut.typing.Union[T.Annotated[int, Attribute("cy")]]')]),  #181 (line in Coconut source)
    Part):  #184 (line in Coconut source)
    """
    data PositiveSize2D
    -- in EMUs (Haskell's positiveSize2D is its constructor)
    """  #188 (line in Coconut source)


    #: positiveSize2D :: Integer -> Integer -> PositiveSize2D
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('x', 'y')  #181 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #181 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #181 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        x: T.Annotated[int, Attribute("cx")]  #181 (line in Coconut source)
        y: T.Annotated[int, Attribute("cy")]  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #181 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #181 (line in Coconut source)
        __iter_getitem__ = None  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #181 (line in Coconut source)

positiveSize2D = PositiveSize2D  #192 (line in Coconut source)


def cmSize2D(x: int, y: int) -> PositiveSize2D:  #195 (line in Coconut source)
    """
    cmSize2D :: Integer -> Integer -> PositiveSize2D
    """  #198 (line in Coconut source)
    return PositiveSize2D(cm2emu(x), cm2emu(y))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmSize2D)  #195 (line in Coconut source)


def cm2emu(cm: int) -> int:  #202 (line in Coconut source)
    """
    cm2emu :: Integer -> Integer
    """  #205 (line in Coconut source)
    return 360000 * cm  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cm2emu)  #202 (line in Coconut source)


class Transform2D(_coconut.NamedTuple("Transform2D", [("rot", 'Angle'), ("flipH", 'bool'), ("flipV", 'bool'), ("offset", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[Point2D], Child("a:off")]]'), ("extents", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[PositiveSize2D], Child("a:ext")]]')]),  #209 (line in Coconut source)
    Part):  #215 (line in Coconut source)
    """
    data Transform2D
    -- rot is in 60000ths of a degree
    """  #219 (line in Coconut source)


    # Shapes:


    #: data ColorChoice = RgbColor Text
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('rot', 'flipH', 'flipV', 'offset', 'extents')  #209 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        rot: Angle  #209 (line in Coconut source)
        flipH: bool  #209 (line in Coconut source)
        flipV: bool  #209 (line in Coconut source)
        offset: T.Annotated[_coconut.typing.Optional[Point2D], Child("a:off")]  #209 (line in Coconut source)
        extents: T.Annotated[_coconut.typing.Optional[PositiveSize2D], Child("a:ext")]  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rot, flipH, flipV, offset, extents,) = _coconut.data_field_getters(5)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #209 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #209 (line in Coconut source)
        __iter_getitem__ = None  #209 (line in Coconut source)
    def __new__(cls,  #209 (line in Coconut source)
        rot: Angle=0,  #210 (line in Coconut source)
        flipH: bool=False,  #211 (line in Coconut source)
        flipV: bool=False,  #212 (line in Coconut source)
        offset: T.Annotated[_coconut.typing.Optional[Point2D], Child("a:off")]=None,  #213 (line in Coconut source)
        extents: T.Annotated[_coconut.typing.Optional[PositiveSize2D], Child("a:ext")]=None):  #214 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rot, flipH, flipV, offset, extents))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #209 (line in Coconut source)
        _field_defaults = {"rot": __new__.__defaults__[0], "flipH": __new__.__defaults__[1], "flipV": __new__.__defaults__[2], "offset": __new__.__defaults__[3], "extents": __new__.__defaults__[4]}  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rot', 'flipH', 'flipV', 'offset', 'extents'))  #209 (line in Coconut source)

if TYPE_CHECKING:  #226 (line in Coconut source)
    ColorChoice = _coconut.TypeAliasType("ColorChoice", 'str')  # type: _coconut.typing.TypeAlias  #226 (line in Coconut source)
else:  #226 (line in Coconut source)
    ColorChoice = _coconut_type_alias('ColorChoice', 'str', _coconut.globals())  #226 (line in Coconut source)



class _coconut_union_FillProperties(_coconut.union_base):  #229 (line in Coconut source)
    """
    data FillProperties = NoFill | SolidFill (Maybe ColorChoice)
    -- the color is like "ff0000"
    """  #233 (line in Coconut source)
    __slots__ = ()  #229 (line in Coconut source)
    if TYPE_CHECKING:  #229 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoFill], _coconut.typing.Type[SolidFill]], ...]]'  #229 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FillProperties]]'  #229 (line in Coconut source)
    else:  #229 (line in Coconut source)
        _coconut_union_variants = ('NoFill', 'SolidFill')  #229 (line in Coconut source)
    # (its element's name says which it is)
    @_coconut_tco  #238 (line in Coconut source)
    def __toXML__(self: FillProperties, *_: T.Any) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
        return _coconut_tail_call_of(_fill_element)(self)  #238 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #229 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FillProperties = _coconut.class_named(_coconut_py_str('FillProperties'))(_coconut_union_FillProperties)  #229 (line in Coconut source)
class NoFill(_coconut_union_FillProperties, _coconut.collections.namedtuple("NoFill", ()), _coconut.union_variant):  #234 (line in Coconut source)
    __slots__ = ()  #234 (line in Coconut source)
    _coconut_is_data = True  #234 (line in Coconut source)
    __match_args__ = ()  #234 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #234 (line in Coconut source)
    def __eq__(self, other):  #234 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #234 (line in Coconut source)
    def __hash__(self):  #234 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #234 (line in Coconut source)
    if not TYPE_CHECKING:  #234 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #234 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #234 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #234 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #234 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #234 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #234 (line in Coconut source)

class SolidFill(_coconut_union_FillProperties, _coconut.NamedTuple("SolidFill", [("color", '_coconut.typing.Optional[ColorChoice]')]), _coconut.union_variant):  #235 (line in Coconut source)
    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('color',)  #235 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        color: _coconut.typing.Optional[ColorChoice]  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (color,) = _coconut.data_field_getters(1)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)
    def __new__(cls, color: _coconut.typing.Optional[ColorChoice]=None):  #235 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (color,))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #235 (line in Coconut source)
        _field_defaults = {"color": __new__.__defaults__[0]}  #235 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('color',))  #235 (line in Coconut source)
if TYPE_CHECKING:  #229 (line in Coconut source)
    FillProperties: _coconut.typing.TypeAlias = NoFill | SolidFill  #229 (line in Coconut source)
else:  #229 (line in Coconut source)
    _coconut_union_FillProperties.__union_variants__ = (NoFill, SolidFill)  #229 (line in Coconut source)
    _coconut_union_FillProperties.__union__ = _coconut_union_FillProperties  #229 (line in Coconut source)
    FillProperties = _coconut_union_FillProperties  #229 (line in Coconut source)

if TYPE_CHECKING:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def _fill_element(fill: FillProperties) -> str:  #241 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #241 (line in Coconut source)
            if _coconut.isinstance(fill, NoFill) or _coconut.isinstance(fill, SolidFill):  #241 (line in Coconut source)
                pass  #241 (line in Coconut source)
            else:  #241 (line in Coconut source)
                _coconut.match_must_be_total(fill)  #241 (line in Coconut source)
        if _coconut.isinstance(fill, NoFill):  #243 (line in Coconut source)
            return tag("a:noFill", {})  #243 (line in Coconut source)
        if _coconut.isinstance(fill, SolidFill) and fill.color is None and _coconut.bool():  #244 (line in Coconut source)
            return tag("a:solidFill", {})  #244 (line in Coconut source)
        if _coconut.isinstance(fill, SolidFill):  #245 (line in Coconut source)
            color = _coconut_sentinel  #245 (line in Coconut source)
            return tag("a:solidFill", {}, tag("a:srgbClr", {"val": color}))  #245 (line in Coconut source)


        raise _coconut.NotImplementedError  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    @_coconut_match_params('1 fill', {"fill": 'FillProperties', "return": 'str'})  #241 (line in Coconut source)
    def _fill_element(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        if not _coconut_match_check_1:  #243 (line in Coconut source)
            if _coconut_match_args_len == 1:  #243 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NoFill):  #243 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is NoFill and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, NoFill, 'NoFill', 0)  #243 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_1 = True  #243 (line in Coconut source)
            if _coconut_match_check_1:  #243 (line in Coconut source)

                return _coconut_tail_call_of(tag)("a:noFill", {})  #243 (line in Coconut source)

        if not _coconut_match_check_1:  #244 (line in Coconut source)
            if not TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], SolidFill)) if _coconut_match_args_len == 1 else False  #244 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #244 (line in Coconut source)
                if _coconut_match_args_len == 1:  #244 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #244 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, SolidFill)):  #244 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is SolidFill and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, SolidFill, 'SolidFill', 1)  #244 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[0] is None):  #244 (line in Coconut source)
                            if not _coconut_match_kwargs:  #244 (line in Coconut source)
                                _coconut_match_check_1 = True  #244 (line in Coconut source)
                if _coconut_match_check_1:  #244 (line in Coconut source)

                    return _coconut_tail_call_of(tag)("a:solidFill", {})  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #245 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #245 (line in Coconut source)
                if _coconut_match_args_len == 1:  #245 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #245 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, SolidFill)):  #245 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is SolidFill and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, SolidFill, 'SolidFill', 1)  #245 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #245 (line in Coconut source)
                            _coconut_match_set_name_color = _coconut_match_temp_9[0]  #245 (line in Coconut source)
                            if not _coconut_match_kwargs:  #245 (line in Coconut source)
                                _coconut_match_check_1 = True  #245 (line in Coconut source)
                if _coconut_match_check_1:  #245 (line in Coconut source)
                    color = _coconut_match_set_name_color  #245 (line in Coconut source)

                    return _coconut_tail_call_of(tag)("a:solidFill", {}, tag("a:srgbClr", {"val": color}))  #245 (line in Coconut source)



        if _coconut_match_check_1 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fill_element', _coconut_match_args, _coconut_match_kwargs)  #241 (line in Coconut source)




def _read_fill(element: Element) -> _coconut.typing.Optional[FillProperties]:  #248 (line in Coconut source)
    """The fill that's in an element, if there is one."""  #249 (line in Coconut source)
    _coconut_where_found_1: T.List[FillProperties] = [  #251 (line in Coconut source)
        NoFill() if (is_named)(el, "a:noFill") else SolidFill(  #252 (line in Coconut source)
            next((x.get("val") for x in children(el, "a:srgbClr")), None))  #253 (line in Coconut source)
        for el in element if (is_named)(el, "a:noFill") or (is_named)(el, "a:solidFill")]  #255 (line in Coconut source)


    #: solidRgb :: Text -> FillProperties
    return _coconut_where_found_1[0] if _coconut_where_found_1 else None  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_fill)  #248 (line in Coconut source)


solidRgb = SolidFill  #260 (line in Coconut source)


class LineProperties(_coconut.NamedTuple("LineProperties", [("fill", '_coconut.typing.Optional[FillProperties]'), ("width", 'int')])):  #263 (line in Coconut source)
    """
    data LineProperties
    -- the width is in EMUs
    """  #267 (line in Coconut source)

    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ('fill', 'width')  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        fill: _coconut.typing.Optional[FillProperties]  #263 (line in Coconut source)
        width: int  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fill, width,) = _coconut.data_field_getters(2)  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)
    def __new__(cls, fill: _coconut.typing.Optional[FillProperties]=None, width: int=0):  #263 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fill, width))  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #263 (line in Coconut source)
        _field_defaults = {"fill": __new__.__defaults__[0], "width": __new__.__defaults__[1]}  #263 (line in Coconut source)

    @_coconut_tco  #269 (line in Coconut source)
    def __toXML__(self, name: str, *_: T.Any) -> str:  #269 (line in Coconut source)
        return _coconut_tail_call_of(tag)(  #269 (line in Coconut source)
            name,  #270 (line in Coconut source)
            {"w": self.width or None},  #271 (line in Coconut source)
            "" if self.fill is None else _fill_element(self.fill))  #272 (line in Coconut source)


    @classmethod  #275 (line in Coconut source)
    @_coconut_tco  #276 (line in Coconut source)
    def __fromXML__(cls, element: Element) -> LineProperties:  #276 (line in Coconut source)
        return _coconut_tail_call_of(cls)(  #276 (line in Coconut source)
            _read_fill(element), in_element_or(element, "w", int, 0))  #277 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fill', 'width'))  #276 (line in Coconut source)

class ShapeProperties(_coconut.NamedTuple("ShapeProperties", [("xfrm", '_coconut.typing.Optional[Transform2D]'), ("geometry", '_coconut.typing.Optional[str]'), ("fill", '_coconut.typing.Optional[FillProperties]'), ("outline", '_coconut.typing.Optional[LineProperties]')])):  #281 (line in Coconut source)
    """
    data ShapeProperties
    -- geometry is the name of a shape, such as "rect", which is the only one
    -- that Haskell's PresetGeometry can be
    """  #291 (line in Coconut source)

    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ('xfrm', 'geometry', 'fill', 'outline')  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        xfrm: _coconut.typing.Optional[Transform2D]  #281 (line in Coconut source)
        geometry: _coconut.typing.Optional[str]  #281 (line in Coconut source)
        fill: _coconut.typing.Optional[FillProperties]  #281 (line in Coconut source)
        outline: _coconut.typing.Optional[LineProperties]  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #281 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xfrm, geometry, fill, outline,) = _coconut.data_field_getters(4)  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)
    def __new__(cls,  #281 (line in Coconut source)
        xfrm: _coconut.typing.Optional[Transform2D]=None,  #282 (line in Coconut source)
        geometry: _coconut.typing.Optional[str]=None,  #283 (line in Coconut source)
        fill: _coconut.typing.Optional[FillProperties]=None,  #284 (line in Coconut source)
        outline: _coconut.typing.Optional[LineProperties]=None):  #285 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xfrm, geometry, fill, outline))  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #281 (line in Coconut source)
        _field_defaults = {"xfrm": __new__.__defaults__[0], "geometry": __new__.__defaults__[1], "fill": __new__.__defaults__[2], "outline": __new__.__defaults__[3]}  #281 (line in Coconut source)

    @_coconut_tco  #293 (line in Coconut source)
    def __toXML__(self, name: str, *_: T.Any) -> str:  #293 (line in Coconut source)
        return _coconut_tail_call_of(tag)(  #293 (line in Coconut source)
            name, {},  #294 (line in Coconut source)
            "" if self.xfrm is None else self.xfrm.__toXML__("a:xfrm"),  #296 (line in Coconut source)
            "" if self.geometry is None else tag("a:prstGeom", {"prst": self.geometry}),  #297 (line in Coconut source)
            "" if self.fill is None else _fill_element(self.fill),  #298 (line in Coconut source)
            "" if self.outline is None else self.outline.__toXML__("a:ln"))  #299 (line in Coconut source)


    @classmethod  #302 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    def __fromXML__(cls, element: Element) -> ShapeProperties:  #303 (line in Coconut source)
        _coconut_where_xfrm_0, _coconut_where_geometry_0, _coconut_where_outline_0 = (child(element, name) for name in ("a:xfrm", "a:prstGeom", "a:ln"))  #310 (line in Coconut source)


        return _coconut_tail_call_of(cls)(None if  #303 (line in Coconut source)
            _coconut_where_xfrm_0 is None else Transform2D.__fromXML__(_coconut_where_xfrm_0), None if  #304 (line in Coconut source)
            _coconut_where_geometry_0 is None else in_element(_coconut_where_geometry_0, "prst", str),  #305 (line in Coconut source)
            _read_fill(element),  #306 (line in Coconut source)
            None if _coconut_where_outline_0 is None else LineProperties.__fromXML__(_coconut_where_outline_0))  #307 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xfrm', 'geometry', 'fill', 'outline'))  #309 (line in Coconut source)

__all__ = [  #314 (line in Coconut source)
    "Angle",  #315 (line in Coconut source)
    "TextVertOverflow",  #316 (line in Coconut source)
    "TextVertical",  #317 (line in Coconut source)
    "TextWrap",  #318 (line in Coconut source)
    "TextAnchoring",  #319 (line in Coconut source)
    "TextCharacterProperties",  #320 (line in Coconut source)
    "TextRun",  #321 (line in Coconut source)
    "TextParagraph",  #322 (line in Coconut source)
    "TextBody",  #323 (line in Coconut source)
    "UnitIdentifier",  #324 (line in Coconut source)
    "Coordinate",  #325 (line in Coconut source)
    "UnqCoordinate",  #326 (line in Coconut source)
    "UniversalMeasure",  #327 (line in Coconut source)
    "Point2D",  #328 (line in Coconut source)
    "unqPoint2D",  #329 (line in Coconut source)
    "PositiveSize2D",  #330 (line in Coconut source)
    "positiveSize2D",  #331 (line in Coconut source)
    "cmSize2D",  #332 (line in Coconut source)
    "cm2emu",  #333 (line in Coconut source)
    "Transform2D",  #334 (line in Coconut source)
    "ColorChoice",  #335 (line in Coconut source)
    "FillProperties",  #336 (line in Coconut source)
    "NoFill",  #337 (line in Coconut source)
    "SolidFill",  #338 (line in Coconut source)
    "solidRgb",  #339 (line in Coconut source)
    "LineProperties",  #340 (line in Coconut source)
    "ShapeProperties"]  #341 (line in Coconut source)
