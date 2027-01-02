#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbd892166

# Compiled with Coconut version 3.4.0-post_dev144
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
from prelude.Text.Megaparsec.Char import char  #24 (line in Coconut source)
from prelude.Text.Megaparsec.Char import eol  #24 (line in Coconut source)


class NormalizedText(_coconut.NamedTuple("NormalizedText", [("actualText", 'str'), ("normalizedText", 'str')])):  #27 (line in Coconut source)
    """
    data NormalizedText = NormalizedText {actualText, normalizedText :: Text}
    -- equal to another if they only differ in case and in the spaces around them
    """  #31 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('actualText', 'normalizedText')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        actualText: str  #27 (line in Coconut source)
        normalizedText: str  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (actualText, normalizedText,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #33 (line in Coconut source)
        return (_coconut.isinstance)(other, NormalizedText) and self.normalizedText == other.normalizedText  #34 (line in Coconut source)


    def __hash__(self) -> int:  #36 (line in Coconut source)
        return hash(self.normalizedText)  #36 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('actualText', 'normalizedText'))  #36 (line in Coconut source)

def normalize(text: str) -> NormalizedText:  #39 (line in Coconut source)
    """normalize :: Text -> NormalizedText"""  #40 (line in Coconut source)
    return NormalizedText(text, text.strip().lower())  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalize)  #39 (line in Coconut source)


class _coconut_union_BlankLine(_coconut.union_base):  #44 (line in Coconut source)
    """data BlankLine = CommentLine Char Text | BlankLine"""  #45 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CommentLine], _coconut.typing.Type[EmptyLine]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BlankLine]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('CommentLine', 'EmptyLine')  #44 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_BlankLine = _coconut.class_named(_coconut_py_str('BlankLine'))(_coconut_union_BlankLine)  #44 (line in Coconut source)
class CommentLine(_coconut_union_BlankLine, _coconut.NamedTuple("CommentLine", [("marker", 'str'), ("text", 'str')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('marker', 'text')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        marker: str  #46 (line in Coconut source)
        text: str  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (marker, text,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('marker', 'text'))  #46 (line in Coconut source)
class EmptyLine(_coconut_union_BlankLine, _coconut.collections.namedtuple("EmptyLine", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)



if TYPE_CHECKING:  #44 (line in Coconut source)
    BlankLine: _coconut.typing.TypeAlias = CommentLine | EmptyLine  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_BlankLine.__union_variants__ = (CommentLine, EmptyLine)  #44 (line in Coconut source)
    _coconut_union_BlankLine.__union__ = _coconut_union_BlankLine  #44 (line in Coconut source)
    BlankLine = _coconut_union_BlankLine  #44 (line in Coconut source)

class IniValue(_coconut.NamedTuple("IniValue", [("vLineNo", 'int'), ("vName", 'str'), ("vValue", 'str'), ("vComments", '_coconut.typing.Sequence[BlankLine]'), ("vCommentedOut", 'bool'), ("vDelimiter", 'str')])):  #50 (line in Coconut source)
    """
    data IniValue = IniValue {vLineNo :: Int, vName, vValue :: Text, vComments :: Seq BlankLine,
        vCommentedOut :: Bool, vDelimiter :: Char}
    -- with the comments before it
    """  #62 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('vLineNo', 'vName', 'vValue', 'vComments', 'vCommentedOut', 'vDelimiter')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        vLineNo: int  #50 (line in Coconut source)
        vName: str  #50 (line in Coconut source)
        vValue: str  #50 (line in Coconut source)
        vComments: _coconut.typing.Sequence[BlankLine]  #50 (line in Coconut source)
        vCommentedOut: bool  #50 (line in Coconut source)
        vDelimiter: str  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vLineNo, vName, vValue, vComments, vCommentedOut, vDelimiter,) = _coconut.data_field_getters(6)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    def __new__(cls,  #50 (line in Coconut source)
        vLineNo: int,  #51 (line in Coconut source)
        vName: str,  #52 (line in Coconut source)
        vValue: str,  #53 (line in Coconut source)
        vComments: _coconut.typing.Sequence[BlankLine]=(),  #54 (line in Coconut source)
        vCommentedOut: bool=False,  #55 (line in Coconut source)
        vDelimiter: str="="):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (vLineNo, vName, vValue, vComments, vCommentedOut, vDelimiter))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2]}  #50 (line in Coconut source)
        _field_defaults = {"vComments": __new__.__defaults__[0], "vCommentedOut": __new__.__defaults__[1], "vDelimiter": __new__.__defaults__[2]}  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vLineNo', 'vName', 'vValue', 'vComments', 'vCommentedOut', 'vDelimiter'))  #50 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #65 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    _Named = _coconut.TypeAliasType("_Named", '(_coconut.typing.Tuple[NormalizedText, _coconut_typevar_A_0])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    _Named = _coconut_type_alias('_Named', '(_coconut.typing.Tuple[NormalizedText, _coconut_typevar_A_0])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #65 (line in Coconut source)



class IniSection(_coconut.NamedTuple("IniSection", [("isName", 'str'), ("isVals", '_coconut.typing.Sequence[_Named[IniValue]]'), ("isStartLine", 'int'), ("isEndLine", 'int'), ("isComments", '_coconut.typing.Sequence[BlankLine]')])):  #68 (line in Coconut source)
    """
    data IniSection = IniSection {isName :: Text, isVals :: Seq (NormalizedText, IniValue),
        isStartLine, isEndLine :: Int, isComments :: Seq BlankLine}
    """  #78 (line in Coconut source)


    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('isName', 'isVals', 'isStartLine', 'isEndLine', 'isComments')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        isName: str  #68 (line in Coconut source)
        isVals: _coconut.typing.Sequence[_Named[IniValue]]  #68 (line in Coconut source)
        isStartLine: int  #68 (line in Coconut source)
        isEndLine: int  #68 (line in Coconut source)
        isComments: _coconut.typing.Sequence[BlankLine]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isName, isVals, isStartLine, isEndLine, isComments,) = _coconut.data_field_getters(5)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    def __new__(cls,  #68 (line in Coconut source)
        isName: str,  #69 (line in Coconut source)
        isVals: _coconut.typing.Sequence[_Named[IniValue]],  #70 (line in Coconut source)
        isStartLine: int=0,  #71 (line in Coconut source)
        isEndLine: int=0,  #72 (line in Coconut source)
        isComments: _coconut.typing.Sequence[BlankLine]=()):  #73 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (isName, isVals, isStartLine, isEndLine, isComments))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #68 (line in Coconut source)
        _field_defaults = {"isStartLine": __new__.__defaults__[0], "isEndLine": __new__.__defaults__[1], "isComments": __new__.__defaults__[2]}  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isName', 'isVals', 'isStartLine', 'isEndLine', 'isComments'))  #68 (line in Coconut source)

class RawIni(_coconut.NamedTuple("RawIni", [("fromRawIni", '_coconut.typing.Sequence[_Named[IniSection]]')])):  #81 (line in Coconut source)
    """newtype RawIni = RawIni {fromRawIni :: Seq (NormalizedText, IniSection)}"""  #82 (line in Coconut source)


    # Reading:

    #: The rest of a line. (config-ini wants a new line after the last one too)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('fromRawIni',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        fromRawIni: _coconut.typing.Sequence[_Named[IniSection]]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromRawIni,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromRawIni',))  #81 (line in Coconut source)

_rest_of_line: Parsec[str] = takeWhileP(Nothing(), (_coconut_complex_partial(_coconut.operator.ne, {1: "\n"}, 2, ()))).__bind__(  #88 (line in Coconut source)
    lambda text: eol.__fmap__(const(())).__alt__(eof).__fmap__(const(text.removesuffix("\r"))))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)

_line_number: Parsec[int] = getSourcePos.__fmap__(lambda pos: int(pos.sourceLine))  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)


@do  #95 (line in Coconut source)
@_coconut_lazy_annotated  #96 (line in Coconut source)
async def _comment() -> Parsec[BlankLine]:  #96 (line in Coconut source)
    marker = await oneOf(";#")  #97 (line in Coconut source)
    return _rest_of_line.__fmap__(_coconut_partial(CommentLine, marker))  #98 (line in Coconut source)



_blanks: Parsec[T.List[BlankLine]] = many(  #101 (line in Coconut source)
    eol.__fmap__(const(EmptyLine())).__alt__(_comment()))  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


@do  #106 (line in Coconut source)
@_coconut_lazy_annotated  #107 (line in Coconut source)
async def _pair() -> Parsec[_Named[IniValue]]:  #107 (line in Coconut source)
    line = await _line_number  #108 (line in Coconut source)
    name = "".join(await some(noneOf("[]=:\n")))  #109 (line in Coconut source)
    delimiter = await oneOf("=:")  #110 (line in Coconut source)
    value = await _rest_of_line  #111 (line in Coconut source)
    return pure((normalize(name), IniValue(line, name, value, (), False, delimiter)))  #112 (line in Coconut source)



if TYPE_CHECKING:  #115 (line in Coconut source)
    _Pairs = _coconut.TypeAliasType("_Pairs", 'T.List[_Named[IniValue]]')  # type: _coconut.typing.TypeAlias  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    _Pairs = _coconut_type_alias('_Pairs', 'T.List[_Named[IniValue]]', _coconut.globals())  #115 (line in Coconut source)



@do  #118 (line in Coconut source)
@_coconut_lazy_annotated  #119 (line in Coconut source)
async def _pairs(  #119 (line in Coconut source)
    comments: T.List[BlankLine],  #120 (line in Coconut source)
    before: _Pairs  #121 (line in Coconut source)
    ) -> Parsec[(_coconut.typing.Tuple[_Pairs, T.List[BlankLine]])]:  #122 (line in Coconut source)
    """And the comments after them, which are the next section's."""  #123 (line in Coconut source)
    _coconut_case_match_to_0 = await optional(_pair())  #124 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
    if TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #125 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #125 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #125 (line in Coconut source)
            _coconut_case_match_check_0 = True  #125 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
        return pure((before, comments))  #126 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #127 (line in Coconut source)
        if TYPE_CHECKING:  #127 (line in Coconut source)
            found = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #127 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #127 (line in Coconut source)
        found = _coconut_case_match_to_0  #127 (line in Coconut source)
        name, value = found.x  #128 (line in Coconut source)
        return _pairs(  #129 (line in Coconut source)
            await _blanks, before + [(name, value._replace(vComments=comments)),])  #130 (line in Coconut source)



@do  #134 (line in Coconut source)
@_coconut_lazy_annotated  #135 (line in Coconut source)
async def _sections(  #135 (line in Coconut source)
    comments: T.List[BlankLine],  #136 (line in Coconut source)
    before: T.List[_Named[IniSection]]  #137 (line in Coconut source)
    ) -> Parsec[RawIni]:  #138 (line in Coconut source)
    start = await _line_number  #139 (line in Coconut source)
    _coconut_case_match_to_1 = await optional(char("["))  #140 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #141 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #141 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #141 (line in Coconut source)
            _coconut_case_match_check_1 = True  #141 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #141 (line in Coconut source)
        await eof  #142 (line in Coconut source)
        return pure(RawIni(before))  #143 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #144 (line in Coconut source)
        name = "".join(await some(noneOf("[]\n"))).strip()  #145 (line in Coconut source)
        await char("]")  #146 (line in Coconut source)
        await _rest_of_line  #147 (line in Coconut source)
        pairs, after = await _pairs(await _blanks, [])  #148 (line in Coconut source)
        end = await _line_number  #149 (line in Coconut source)
        return _sections(  #150 (line in Coconut source)
            after,  #151 (line in Coconut source)
            before + [  #152 (line in Coconut source)
                (normalize(name), IniSection(name, pairs, start, end, comments)),])  #153 (line in Coconut source)



@_coconut_tco  #158 (line in Coconut source)
def parseRawIni(text: str) -> Either[str, RawIni]:  #158 (line in Coconut source)
    """parseRawIni :: Text -> Either String RawIni"""  #159 (line in Coconut source)
    _coconut_case_match_to_2 = runParser(_blanks.__bind__(_coconut_complex_partial(_sections, {1: []}, 2, ())), "ini file", text)  #160 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #161 (line in Coconut source)
    if TYPE_CHECKING:  #161 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #161 (line in Coconut source)
        _coconut_match_set_name_errors = _coconut.unmatched  #161 (line in Coconut source)
        errors = _coconut.unmatched  #161 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #161 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #161 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_match_temp_2[0]  #161 (line in Coconut source)
            _coconut_case_match_check_2 = True  #161 (line in Coconut source)
    if _coconut_case_match_check_2:  #161 (line in Coconut source)
        errors = _coconut_match_set_name_errors  #161 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #161 (line in Coconut source)
        return _coconut_tail_call_of(Left)(errorBundlePretty(errors))  #161 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #162 (line in Coconut source)
            _coconut_match_set_name_raw = _coconut.unmatched  #162 (line in Coconut source)
            raw = _coconut.unmatched  #162 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #162 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #162 (line in Coconut source)
                _coconut_match_set_name_raw = _coconut_match_temp_3[0]  #162 (line in Coconut source)
                _coconut_case_match_check_2 = True  #162 (line in Coconut source)
        if _coconut_case_match_check_2:  #162 (line in Coconut source)
            raw = _coconut_match_set_name_raw  #162 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #162 (line in Coconut source)
            return _coconut_tail_call_of(Right)(raw)  #162 (line in Coconut source)


    # Writing:


    if _coconut_case_match_check_2 is False:  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #160 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #160 (line in Coconut source)
                _coconut.match_already_handled()  #160 (line in Coconut source)
            else:  #160 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #160 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #160 (line in Coconut source)

    raise _coconut_MatchError('match runParser(_blanks.__bind__(_sections$(?, [])), "ini file", text):', _coconut_case_match_to_2)  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRawIni)  #158 (line in Coconut source)


def _show_blank(line: BlankLine) -> str:  #168 (line in Coconut source)
    _coconut_case_match_to_3 = line  #169 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #170 (line in Coconut source)
    if TYPE_CHECKING:  #170 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #170 (line in Coconut source)
        _coconut_match_set_name_marker = _coconut.unmatched  #170 (line in Coconut source)
        _coconut_match_set_name_text = _coconut.unmatched  #170 (line in Coconut source)
        marker = _coconut.unmatched  #170 (line in Coconut source)
        text = _coconut.unmatched  #170 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, CommentLine):  #170 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is CommentLine and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, CommentLine, 'CommentLine', 2)  #170 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #170 (line in Coconut source)
            _coconut_match_set_name_marker = _coconut_match_temp_4[0]  #170 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_4[1]  #170 (line in Coconut source)
            _coconut_case_match_check_3 = True  #170 (line in Coconut source)
    if _coconut_case_match_check_3:  #170 (line in Coconut source)
        marker = _coconut_match_set_name_marker  #170 (line in Coconut source)
        text = _coconut_match_set_name_text  #170 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #170 (line in Coconut source)
        return f"{marker}{text}\n"  #170 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #171 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, EmptyLine):  #171 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is EmptyLine and _coconut.len(_coconut_case_match_to_3) == 0 else _coconut_match_data_fields(_coconut_case_match_to_3, EmptyLine, 'EmptyLine', 0)  #171 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #171 (line in Coconut source)
                _coconut_case_match_check_3 = True  #171 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #171 (line in Coconut source)
            return "\n"  #171 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #169 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, CommentLine) or _coconut.isinstance(_coconut_case_match_to_3, EmptyLine):  #169 (line in Coconut source)
                _coconut.match_already_handled()  #169 (line in Coconut source)
            else:  #169 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #169 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #169 (line in Coconut source)

    raise _coconut_MatchError('match line:', _coconut_case_match_to_3)  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_blank)  #168 (line in Coconut source)


def _show_value(value: IniValue) -> str:  #174 (line in Coconut source)
    return "".join(map(_show_blank, value.vComments)) + (  #175 (line in Coconut source)
        f"{'# ' if value.vCommentedOut else ''}{value.vName}{value.vDelimiter}{value.vValue}\n")  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_value)  #174 (line in Coconut source)


def printRawIni(raw: RawIni) -> str:  #180 (line in Coconut source)
    """printRawIni :: RawIni -> Text -- just as it was, except for the last comments"""  #181 (line in Coconut source)
    return "".join(  #182 (line in Coconut source)
        ["".join(map(_show_blank, section.isComments)) + f"[{section.isName}]\n"  #183 (line in Coconut source)
        + "".join([_show_value(value) for _coconut_comp__, value in section.isVals])  #184 (line in Coconut source)
        for _, section in raw.fromRawIni])  #185 (line in Coconut source)


# Looking things up:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printRawIni)  #180 (line in Coconut source)


def lookupSection(name: str, raw: RawIni) -> T.List[IniSection]:  #192 (line in Coconut source)
    """lookupSection :: Text -> RawIni -> Seq IniSection -- there can be several"""  #193 (line in Coconut source)
    return [section for other, section in raw.fromRawIni if other == normalize(name)]  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupSection)  #192 (line in Coconut source)


def lookupValue(name: str, section: IniSection) -> T.List[IniValue]:  #197 (line in Coconut source)
    """lookupValue :: Text -> IniSection -> Seq IniValue"""  #198 (line in Coconut source)
    return [value for other, value in section.isVals if other == normalize(name)]  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupValue)  #197 (line in Coconut source)


def lookupInSection(section: str, option: str, raw: RawIni) -> T.List[str]:  #202 (line in Coconut source)
    """lookupInSection :: Text -> Text -> RawIni -> Seq Text -- in the first section with the name that has it"""  #203 (line in Coconut source)
    return next((  #204 (line in Coconut source)
        [value.vValue for value in found]  #205 (line in Coconut source)
        for one in lookupSection(section, raw)  #206 (line in Coconut source)
        for found in [lookupValue(option, one),]  #207 (line in Coconut source)
        if found), [])  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupInSection)  #202 (line in Coconut source)


__all__ = [  #212 (line in Coconut source)
    "NormalizedText",  #213 (line in Coconut source)
    "normalize",  #214 (line in Coconut source)
    "BlankLine",  #215 (line in Coconut source)
    "IniValue",  #216 (line in Coconut source)
    "IniSection",  #217 (line in Coconut source)
    "RawIni",  #218 (line in Coconut source)
    "parseRawIni",  #219 (line in Coconut source)
    "printRawIni",  #220 (line in Coconut source)
    "lookupSection",  #221 (line in Coconut source)
    "lookupValue",  #222 (line in Coconut source)
    "lookupInSection",  #223 (line in Coconut source)
    "CommentLine",  #224 (line in Coconut source)
    "EmptyLine"]  #225 (line in Coconut source)
