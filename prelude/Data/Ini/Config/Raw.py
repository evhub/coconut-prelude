#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x99da428d

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Data/Ini/Config/Raw.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Ini.Config.Raw: an INI file as it was written, with its comments and
where everything is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #11 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #11 (line in Coconut source)
from prelude.Text.Megaparsec import errorBundlePretty  #11 (line in Coconut source)
from prelude.Text.Megaparsec import getSourcePos  #11 (line in Coconut source)
from prelude.Text.Megaparsec import many  #11 (line in Coconut source)
from prelude.Text.Megaparsec import noneOf  #11 (line in Coconut source)
from prelude.Text.Megaparsec import oneOf  #11 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #11 (line in Coconut source)
from prelude.Text.Megaparsec import runParser  #11 (line in Coconut source)
from prelude.Text.Megaparsec import some  #11 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhileP  #11 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char  #14 (line in Coconut source)
from prelude.Text.Megaparsec.Char import eol  #14 (line in Coconut source)


class NormalizedText(_coconut.typing.NamedTuple("NormalizedText", [("actualText", 'str'), ("normalizedText", 'str')])):  #17 (line in Coconut source)
    """
    data NormalizedText = NormalizedText {actualText, normalizedText :: Text}
    -- equal to another if they only differ in case and in the spaces around them
    """  #21 (line in Coconut source)

    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('actualText', 'normalizedText')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        actualText: str  #17 (line in Coconut source)
        normalizedText: str  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (actualText, normalizedText,) = _coconut.data_field_getters(2)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #23 (line in Coconut source)
        return (isinstance)(other, NormalizedText) and self.normalizedText == other.normalizedText  #24 (line in Coconut source)


    def __hash__(self) -> int:  #26 (line in Coconut source)
        return hash(self.normalizedText)  #26 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('actualText', 'normalizedText'))  #26 (line in Coconut source)

def normalize(text: str) -> NormalizedText:  #29 (line in Coconut source)
    """normalize :: Text -> NormalizedText"""  #30 (line in Coconut source)
    return NormalizedText(text, text.strip().lower())  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalize)  #29 (line in Coconut source)


class _coconut_union_BlankLine(_coconut.union_base):  #34 (line in Coconut source)
    """data BlankLine = CommentLine Char Text | BlankLine"""  #35 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CommentLine], _coconut.typing.Type[EmptyLine]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BlankLine]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('CommentLine', 'EmptyLine')  #34 (line in Coconut source)
_coconut.class_named(_coconut_py_str('BlankLine'))(_coconut_union_BlankLine)  #34 (line in Coconut source)
class CommentLine(_coconut_union_BlankLine, _coconut.typing.NamedTuple("CommentLine", [("marker", 'str'), ("text", 'str')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('marker', 'text')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        marker: str  #36 (line in Coconut source)
        text: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (marker, text,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('marker', 'text'))  #36 (line in Coconut source)
class EmptyLine(_coconut_union_BlankLine, _coconut.collections.namedtuple("EmptyLine", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)



if TYPE_CHECKING:  #34 (line in Coconut source)
    BlankLine = CommentLine | EmptyLine  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_BlankLine.__union_variants__ = (CommentLine, EmptyLine)  #34 (line in Coconut source)
    _coconut_union_BlankLine.__union__ = _coconut_union_BlankLine  #34 (line in Coconut source)
    BlankLine = _coconut_union_BlankLine  #34 (line in Coconut source)

class IniValue(_coconut.typing.NamedTuple("IniValue", [("vLineNo", 'int'), ("vName", 'str'), ("vValue", 'str'), ("vComments", '_coconut.typing.Sequence[BlankLine]'), ("vCommentedOut", 'bool'), ("vDelimiter", 'str')])):  #40 (line in Coconut source)
    """
    data IniValue = IniValue {vLineNo :: Int, vName, vValue :: Text, vComments :: Seq BlankLine,
        vCommentedOut :: Bool, vDelimiter :: Char}
    -- with the comments before it
    """  #52 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('vLineNo', 'vName', 'vValue', 'vComments', 'vCommentedOut', 'vDelimiter')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        vLineNo: int  #40 (line in Coconut source)
        vName: str  #40 (line in Coconut source)
        vValue: str  #40 (line in Coconut source)
        vComments: _coconut.typing.Sequence[BlankLine]  #40 (line in Coconut source)
        vCommentedOut: bool  #40 (line in Coconut source)
        vDelimiter: str  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vLineNo, vName, vValue, vComments, vCommentedOut, vDelimiter,) = _coconut.data_field_getters(6)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    def __new__(cls,  #40 (line in Coconut source)
        vLineNo: int,  #41 (line in Coconut source)
        vName: str,  #42 (line in Coconut source)
        vValue: str,  #43 (line in Coconut source)
        vComments: _coconut.typing.Sequence[BlankLine]=(),  #44 (line in Coconut source)
        vCommentedOut: bool=False,  #45 (line in Coconut source)
        vDelimiter: str="="):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (vLineNo, vName, vValue, vComments, vCommentedOut, vDelimiter))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2]}  #40 (line in Coconut source)
        _field_defaults = {"vComments": __new__.__defaults__[0], "vCommentedOut": __new__.__defaults__[1], "vDelimiter": __new__.__defaults__[2]}  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vLineNo', 'vName', 'vValue', 'vComments', 'vCommentedOut', 'vDelimiter'))  #40 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #55 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    _Named = _coconut.TypeAliasType("_Named", '(_coconut.typing.Tuple[NormalizedText, _coconut_typevar_A_0])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    _Named = _coconut_type_alias('_Named', '(_coconut.typing.Tuple[NormalizedText, _coconut_typevar_A_0])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #55 (line in Coconut source)



class IniSection(_coconut.typing.NamedTuple("IniSection", [("isName", 'str'), ("isVals", '_coconut.typing.Sequence[_Named[IniValue]]'), ("isStartLine", 'int'), ("isEndLine", 'int'), ("isComments", '_coconut.typing.Sequence[BlankLine]')])):  #58 (line in Coconut source)
    """
    data IniSection = IniSection {isName :: Text, isVals :: Seq (NormalizedText, IniValue),
        isStartLine, isEndLine :: Int, isComments :: Seq BlankLine}
    """  #68 (line in Coconut source)


    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('isName', 'isVals', 'isStartLine', 'isEndLine', 'isComments')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        isName: str  #58 (line in Coconut source)
        isVals: _coconut.typing.Sequence[_Named[IniValue]]  #58 (line in Coconut source)
        isStartLine: int  #58 (line in Coconut source)
        isEndLine: int  #58 (line in Coconut source)
        isComments: _coconut.typing.Sequence[BlankLine]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isName, isVals, isStartLine, isEndLine, isComments,) = _coconut.data_field_getters(5)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    def __new__(cls,  #58 (line in Coconut source)
        isName: str,  #59 (line in Coconut source)
        isVals: _coconut.typing.Sequence[_Named[IniValue]],  #60 (line in Coconut source)
        isStartLine: int=0,  #61 (line in Coconut source)
        isEndLine: int=0,  #62 (line in Coconut source)
        isComments: _coconut.typing.Sequence[BlankLine]=()):  #63 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (isName, isVals, isStartLine, isEndLine, isComments))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #58 (line in Coconut source)
        _field_defaults = {"isStartLine": __new__.__defaults__[0], "isEndLine": __new__.__defaults__[1], "isComments": __new__.__defaults__[2]}  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isName', 'isVals', 'isStartLine', 'isEndLine', 'isComments'))  #58 (line in Coconut source)

class RawIni(_coconut.typing.NamedTuple("RawIni", [("fromRawIni", '_coconut.typing.Sequence[_Named[IniSection]]')])):  #71 (line in Coconut source)
    """newtype RawIni = RawIni {fromRawIni :: Seq (NormalizedText, IniSection)}"""  #72 (line in Coconut source)


# Reading:

#: The rest of a line. (config-ini wants a new line after the last one too)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('fromRawIni',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        fromRawIni: _coconut.typing.Sequence[_Named[IniSection]]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromRawIni,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromRawIni',))  #71 (line in Coconut source)

_rest_of_line: Parsec[str] = takeWhileP(Nothing(), (_coconut_complex_partial(_coconut.operator.ne, {1: "\n"}, 2, ()))).__bind__(  #78 (line in Coconut source)
    lambda text: eol.__fmap__(const(())).__alt__(eof).__fmap__(const(text.removesuffix("\r"))))  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

_line_number: Parsec[int] = getSourcePos.__fmap__(lambda pos: int(pos.sourceLine))  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


@do  #85 (line in Coconut source)
async def _comment() -> Parsec[BlankLine]:  #86 (line in Coconut source)
    marker = await oneOf(";#")  #87 (line in Coconut source)
    return _rest_of_line.__fmap__(_coconut_partial(CommentLine, marker))  #88 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment)  #85 (line in Coconut source)


_blanks: Parsec[T.List[BlankLine]] = many(eol.__fmap__(const(EmptyLine())).__alt__(_comment()))  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)


@do  #94 (line in Coconut source)
async def _pair() -> Parsec[_Named[IniValue]]:  #95 (line in Coconut source)
    line = await _line_number  #96 (line in Coconut source)
    name = "".join(await some(noneOf("[]=:\n")))  #97 (line in Coconut source)
    delimiter = await oneOf("=:")  #98 (line in Coconut source)
    value = await _rest_of_line  #99 (line in Coconut source)
    return pure((normalize(name), IniValue(line, name, value, (), False, delimiter)))  #100 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair)  #94 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    _Pairs = _coconut.TypeAliasType("_Pairs", 'T.List[_Named[IniValue]]')  # type: _coconut.typing.TypeAlias  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    _Pairs = _coconut_type_alias('_Pairs', 'T.List[_Named[IniValue]]', _coconut.globals())  #103 (line in Coconut source)



@do  #106 (line in Coconut source)
async def _pairs(comments: T.List[BlankLine], before: _Pairs) -> Parsec[(_coconut.typing.Tuple[_Pairs, T.List[BlankLine]])]:  #107 (line in Coconut source)
    """And the comments after them, which are the next section's."""  #108 (line in Coconut source)
    _coconut_case_match_to_0 = await optional(_pair())  #109 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
    if TYPE_CHECKING:  #110 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #110 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #110 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #110 (line in Coconut source)
            _coconut_case_match_check_0 = True  #110 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
        return pure((before, comments))  #111 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            found = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #112 (line in Coconut source)
            finally: pass  #112 (line in Coconut source)
        found = _coconut_case_match_to_0  #112 (line in Coconut source)
        name, value = found.x  #113 (line in Coconut source)
        return _pairs(await _blanks, before + [(name, value._replace(vComments=comments)),])  #114 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #106 (line in Coconut source)


@do  #117 (line in Coconut source)
async def _sections(comments: T.List[BlankLine], before: T.List[_Named[IniSection]]) -> Parsec[RawIni]:  #118 (line in Coconut source)
    start = await _line_number  #119 (line in Coconut source)
    _coconut_case_match_to_1 = await optional(char("["))  #120 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #121 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #121 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #121 (line in Coconut source)
            _coconut_case_match_check_1 = True  #121 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #121 (line in Coconut source)
        await eof  #122 (line in Coconut source)
        return pure(RawIni(before))  #123 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #124 (line in Coconut source)
        name = "".join(await some(noneOf("[]\n"))).strip()  #125 (line in Coconut source)
        await char("]")  #126 (line in Coconut source)
        await _rest_of_line  #127 (line in Coconut source)
        pairs, after = await _pairs(await _blanks, [])  #128 (line in Coconut source)
        end = await _line_number  #129 (line in Coconut source)
        return _sections(after, before + [(normalize(name), IniSection(name, pairs, start, end, comments)),])  #130 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sections)  #117 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def parseRawIni(text: str) -> Either[str, RawIni]:  #133 (line in Coconut source)
    """parseRawIni :: Text -> Either String RawIni"""  #134 (line in Coconut source)
    _coconut_case_match_to_2 = runParser(_blanks.__bind__(_coconut_complex_partial(_sections, {1: []}, 2, ())), "ini file", text)  #135 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #136 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #136 (line in Coconut source)
        _coconut_match_set_name_errors = _coconut_sentinel  #136 (line in Coconut source)
        errors = _coconut_sentinel  #136 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left):  #136 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #136 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_match_temp_2[0]  #136 (line in Coconut source)
            _coconut_case_match_check_2 = True  #136 (line in Coconut source)
    if _coconut_case_match_check_2:  #136 (line in Coconut source)
        errors = _coconut_match_set_name_errors  #136 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #136 (line in Coconut source)
        return _coconut_tail_call_of(Left)(errorBundlePretty(errors))  #136 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #137 (line in Coconut source)
        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #137 (line in Coconut source)
            _coconut_match_set_name_raw = _coconut_sentinel  #137 (line in Coconut source)
            raw = _coconut_sentinel  #137 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right):  #137 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #137 (line in Coconut source)
                _coconut_match_set_name_raw = _coconut_match_temp_3[0]  #137 (line in Coconut source)
                _coconut_case_match_check_2 = True  #137 (line in Coconut source)
        if _coconut_case_match_check_2:  #137 (line in Coconut source)
            raw = _coconut_match_set_name_raw  #137 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #137 (line in Coconut source)
            return _coconut_tail_call_of(Right)(raw)  #137 (line in Coconut source)


# Writing:


    if _coconut_case_match_check_2 is False:  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #135 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #135 (line in Coconut source)
                _coconut.match_already_handled()  #135 (line in Coconut source)
            else:  #135 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #135 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #135 (line in Coconut source)

    raise _coconut_MatchError('match runParser(_blanks.__bind__(_sections$(?, [])), "ini file", text):', _coconut_case_match_to_2)  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRawIni)  #133 (line in Coconut source)


def _show_blank(line: BlankLine) -> str:  #143 (line in Coconut source)
    _coconut_case_match_to_3 = line  #144 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #145 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #145 (line in Coconut source)
        _coconut_match_set_name_marker = _coconut_sentinel  #145 (line in Coconut source)
        _coconut_match_set_name_text = _coconut_sentinel  #145 (line in Coconut source)
        marker = _coconut_sentinel  #145 (line in Coconut source)
        text = _coconut_sentinel  #145 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, CommentLine):  #145 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is CommentLine and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, CommentLine, 'CommentLine', 2)  #145 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #145 (line in Coconut source)
            _coconut_match_set_name_marker = _coconut_match_temp_4[0]  #145 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_4[1]  #145 (line in Coconut source)
            _coconut_case_match_check_3 = True  #145 (line in Coconut source)
    if _coconut_case_match_check_3:  #145 (line in Coconut source)
        marker = _coconut_match_set_name_marker  #145 (line in Coconut source)
        text = _coconut_match_set_name_text  #145 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #145 (line in Coconut source)
        return f"{marker}{text}\n"  #145 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #146 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, EmptyLine):  #146 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is EmptyLine and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, EmptyLine, 'EmptyLine', 0)  #146 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #146 (line in Coconut source)
                _coconut_case_match_check_3 = True  #146 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #146 (line in Coconut source)
            return "\n"  #146 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #144 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, CommentLine) or _coconut.isinstance(_coconut_case_match_to_3, EmptyLine):  #144 (line in Coconut source)
                _coconut.match_already_handled()  #144 (line in Coconut source)
            else:  #144 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #144 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #144 (line in Coconut source)

    raise _coconut_MatchError('match line:', _coconut_case_match_to_3)  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_blank)  #143 (line in Coconut source)


def _show_value(value: IniValue) -> str:  #149 (line in Coconut source)
    return "".join(map(_show_blank, value.vComments)) + (  #150 (line in Coconut source)
        f"{'# ' if value.vCommentedOut else ''}{value.vName}{value.vDelimiter}{value.vValue}\n")  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_value)  #149 (line in Coconut source)


def printRawIni(raw: RawIni) -> str:  #155 (line in Coconut source)
    """printRawIni :: RawIni -> Text -- just as it was, except for the last comments"""  #156 (line in Coconut source)
    return "".join(  #157 (line in Coconut source)
        ("".join(map(_show_blank, section.isComments)) + f"[{section.isName}]\n"  #158 (line in Coconut source)
        + "".join((_show_value(value) for _, value in section.isVals))  #159 (line in Coconut source)
        for _, section in raw.fromRawIni))  #160 (line in Coconut source)


# Looking things up:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printRawIni)  #155 (line in Coconut source)


def lookupSection(name: str, raw: RawIni) -> T.List[IniSection]:  #167 (line in Coconut source)
    """lookupSection :: Text -> RawIni -> Seq IniSection -- there can be several"""  #168 (line in Coconut source)
    return [section for other, section in raw.fromRawIni if other == normalize(name)]  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupSection)  #167 (line in Coconut source)


def lookupValue(name: str, section: IniSection) -> T.List[IniValue]:  #172 (line in Coconut source)
    """lookupValue :: Text -> IniSection -> Seq IniValue"""  #173 (line in Coconut source)
    return [value for other, value in section.isVals if other == normalize(name)]  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupValue)  #172 (line in Coconut source)


def lookupInSection(section: str, option: str, raw: RawIni) -> T.List[str]:  #177 (line in Coconut source)
    """lookupInSection :: Text -> Text -> RawIni -> Seq Text -- in the first section with the name that has it"""  #178 (line in Coconut source)
    return next((  #179 (line in Coconut source)
        [value.vValue for value in found]  #180 (line in Coconut source)
        for one in lookupSection(section, raw)  #181 (line in Coconut source)
        for found in [lookupValue(option, one),]  #182 (line in Coconut source)
        if found), [])  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupInSection)  #177 (line in Coconut source)


__all__ = [  #187 (line in Coconut source)
    "NormalizedText",  #188 (line in Coconut source)
    "normalize",  #189 (line in Coconut source)
    "BlankLine",  #190 (line in Coconut source)
    "IniValue",  #191 (line in Coconut source)
    "IniSection",  #192 (line in Coconut source)
    "RawIni",  #193 (line in Coconut source)
    "parseRawIni",  #194 (line in Coconut source)
    "printRawIni",  #195 (line in Coconut source)
    "lookupSection",  #196 (line in Coconut source)
    "lookupValue",  #197 (line in Coconut source)
    "lookupInSection",  #198 (line in Coconut source)
    "CommentLine",  #199 (line in Coconut source)
    "EmptyLine"]  #200 (line in Coconut source)
