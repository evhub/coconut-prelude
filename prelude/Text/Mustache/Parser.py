#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4b0ce7ca

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Mustache/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Mustache.Parser: from the text of a mustache template to its syntax tree.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude import _coconut_op_U3e_U3e_U3e_U3d  #7 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #7 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Monad import void  #11 (line in Coconut source)
from prelude.Data.Char import isAlphaNum  #12 (line in Coconut source)
from prelude.Data.Char import isSpace  #12 (line in Coconut source)
from prelude.Text.Mustache.Types import DataIdentifier  #13 (line in Coconut source)
from prelude.Text.Mustache.Types import Implicit  #13 (line in Coconut source)
from prelude.Text.Mustache.Types import InvertedSection  #13 (line in Coconut source)
from prelude.Text.Mustache.Types import NamedData  #13 (line in Coconut source)
from prelude.Text.Mustache.Types import Node  #13 (line in Coconut source)
from prelude.Text.Mustache.Types import Partial  #13 (line in Coconut source)
from prelude.Text.Mustache.Types import STree  #13 (line in Coconut source)
from prelude.Text.Mustache.Types import Section  #13 (line in Coconut source)
from prelude.Text.Mustache.Types import TextBlock  #13 (line in Coconut source)
from prelude.Text.Mustache.Types import Variable  #13 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #25 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #25 (line in Coconut source)
from prelude.Text.Parsec import anyChar  #25 (line in Coconut source)
from prelude.Text.Parsec import char  #25 (line in Coconut source)
from prelude.Text.Parsec import choice  #25 (line in Coconut source)
from prelude.Text.Parsec import eof  #25 (line in Coconut source)
from prelude.Text.Parsec import getState  #25 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #25 (line in Coconut source)
from prelude.Text.Parsec import many  #25 (line in Coconut source)
from prelude.Text.Parsec import manyTill  #25 (line in Coconut source)
from prelude.Text.Parsec import modifyState  #25 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #25 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #25 (line in Coconut source)
from prelude.Text.Parsec import option  #25 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #25 (line in Coconut source)
from prelude.Text.Parsec import runParser  #25 (line in Coconut source)
from prelude.Text.Parsec import satisfy  #25 (line in Coconut source)
from prelude.Text.Parsec import skipMany  #25 (line in Coconut source)
from prelude.Text.Parsec import space  #25 (line in Coconut source)
from prelude.Text.Parsec import spaces  #25 (line in Coconut source)
from prelude.Text.Parsec import string  #25 (line in Coconut source)
from prelude.Text.Parsec import try_  #25 (line in Coconut source)

sectionBegin = "#"  #50 (line in Coconut source)
sectionEnd = "/"  #51 (line in Coconut source)
invertedSectionBegin = "^"  #52 (line in Coconut source)
unescape2 = ("{", "}")  #53 (line in Coconut source)
unescape1 = "&"  #54 (line in Coconut source)
delimiterChange = "="  #55 (line in Coconut source)
nestingSeparator = "."  #56 (line in Coconut source)


class MustacheConf(_coconut.NamedTuple("MustacheConf", [("delimiters", '(_coconut.typing.Tuple[str, str])')])):  #59 (line in Coconut source)
    """
    data MustacheConf = MustacheConf {delimiters :: (String, String)}
    """  #62 (line in Coconut source)


    #: defaultConf :: MustacheConf
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('delimiters',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        delimiters: (_coconut.typing.Tuple[str, str])  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delimiters,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delimiters',))  #59 (line in Coconut source)

defaultConf: MustacheConf = MustacheConf(("{{", "}}"))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


class MustacheState(_coconut.NamedTuple("MustacheState", [("delimiters", '(_coconut.typing.Tuple[str, str])'), ("text", 'str'), ("at_beginning", 'bool'), ("section", 'Maybe[DataIdentifier]')])):  #69 (line in Coconut source)
    """
    data MustacheState
    -- the delimiters, the text since the last tag, whether this is the
    --  beginning of a line, and the section that has to end next
    """  #79 (line in Coconut source)


    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('delimiters', 'text', 'at_beginning', 'section')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        delimiters: (_coconut.typing.Tuple[str, str])  #69 (line in Coconut source)
        text: str  #69 (line in Coconut source)
        at_beginning: bool  #69 (line in Coconut source)
        section: Maybe[DataIdentifier]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delimiters, text, at_beginning, section,) = _coconut.data_field_getters(4)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    def __new__(cls,  #69 (line in Coconut source)
        delimiters: (_coconut.typing.Tuple[str, str]),  #70 (line in Coconut source)
        text: str="",  #71 (line in Coconut source)
        at_beginning: bool=True,  #72 (line in Coconut source)
        section: Maybe[DataIdentifier]=nothing):  #73 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (delimiters, text, at_beginning, section))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #69 (line in Coconut source)
        _field_defaults = {"text": __new__.__defaults__[0], "at_beginning": __new__.__defaults__[1], "section": __new__.__defaults__[2]}  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delimiters', 'text', 'at_beginning', 'section'))  #69 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #82 (line in Coconut source)
if TYPE_CHECKING:  #82 (line in Coconut source)
    Parser = _coconut.TypeAliasType("Parser", 'Parsec[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    Parser = _coconut_type_alias('Parser', 'Parsec[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #82 (line in Coconut source)



class _coconut_union__Tag(_coconut.union_base):  #85 (line in Coconut source)
    """What a tag turned out to be."""  #86 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Begin], _coconut.typing.Type[_End], _coconut.typing.Type[_Tagged], _coconut.typing.Type[_Handled]], ...]]'  #85 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Tag]]'  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        _coconut_union_variants = ('_Begin', '_End', '_Tagged', '_Handled')  #85 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Tag = _coconut.class_named(_coconut_py_str('_Tag'))(_coconut_union__Tag)  #85 (line in Coconut source)
class _Begin(_coconut_union__Tag, _coconut.NamedTuple("_Begin", [("inverted", 'bool'), ("name", 'DataIdentifier')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('inverted', 'name')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        inverted: bool  #87 (line in Coconut source)
        name: DataIdentifier  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inverted, name,) = _coconut.data_field_getters(2)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inverted', 'name'))  #87 (line in Coconut source)
class _End(_coconut_union__Tag, _coconut.NamedTuple("_End", [("name", 'DataIdentifier')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('name',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        name: DataIdentifier  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #88 (line in Coconut source)
class _Tagged(_coconut_union__Tag, _coconut.NamedTuple("_Tagged", [("node", 'Node')]), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('node',)  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        node: Node  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (node,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('node',))  #89 (line in Coconut source)
class _Handled(_coconut_union__Tag, _coconut.collections.namedtuple("_Handled", ()), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ()  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)



if TYPE_CHECKING:  #85 (line in Coconut source)
    _Tag: _coconut.typing.TypeAlias = _Begin | _End | _Tagged | _Handled  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    _coconut_union__Tag.__union_variants__ = (_Begin, _End, _Tagged, _Handled)  #85 (line in Coconut source)
    _coconut_union__Tag.__union__ = _coconut_union__Tag  #85 (line in Coconut source)
    _Tag = _coconut_union__Tag  #85 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def parse(name: str, text: str) -> Either[ParseError, STree]:  #93 (line in Coconut source)
    """
    parse :: FilePath -> Text -> Either ParseError STree
    -- the syntax tree of a template
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(parseWithConf)(defaultConf, name, text)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def parseWithConf(  #101 (line in Coconut source)
    conf: MustacheConf,  #102 (line in Coconut source)
    name: str,  #103 (line in Coconut source)
    text: str  #104 (line in Coconut source)
    ) -> Either[ParseError, STree]:  #105 (line in Coconut source)
    """
    parseWithConf :: MustacheConf -> FilePath -> Text -> Either ParseError STree
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(runParser)(_text(), MustacheState(conf.delimiters), name, text)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseWithConf)  #101 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _set(**changes: T.Any) -> Parser[Unit]:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _coconut_lambda_0(s: MustacheState):  #113 (line in Coconut source)
        return _coconut_tail_call_of(s._replace)(**changes)  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #112 (line in Coconut source)
        lambda: {"MustacheState": lambda: MustacheState})  #113 (line in Coconut source)



    return _coconut_tail_call_of(modifyState)(_coconut_lambda_0)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #112 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _push(text: str) -> Parser[Unit]:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def _coconut_lambda_1(s: MustacheState):  #118 (line in Coconut source)
        return _coconut_tail_call_of(s._replace)(text=s.text + text)  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #117 (line in Coconut source)
        lambda: {"MustacheState": lambda: MustacheState})  #118 (line in Coconut source)



    return _coconut_tail_call_of(modifyState)(_coconut_lambda_1)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #117 (line in Coconut source)


_end_of_line: Parser[str] = try_((_coconut_op_U3e_U3e_U3e_U3d)(  #122 (line in Coconut source)
    option("", string("\r")), (lambda r: (_coconut_op_U3c_U24_U3e)((_coconut_left_section(_coconut.operator.add, r)), string("\n")))))  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)
_blanks: Parser[T.List[str]] = many(oneOf(" \t"))  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


@do  #128 (line in Coconut source)
@_coconut_lazy_annotated  #129 (line in Coconut source)
async def _text() -> Parser[STree]:  #129 (line in Coconut source)
    state: MustacheState = await getState  #130 (line in Coconut source)
    return _line() if state.at_beginning else _rest_of_line()  #131 (line in Coconut source)



@do  #134 (line in Coconut source)
@_coconut_lazy_annotated  #135 (line in Coconut source)
async def _rest_of_line() -> Parser[STree]:  #135 (line in Coconut source)
    state: MustacheState = await getState  #136 (line in Coconut source)
    start, _ = state.delimiters  #137 (line in Coconut source)
    text = await many(noneOf(start[0] + "\n\r"))  #138 (line in Coconut source)
    await _push("".join(text))  #139 (line in Coconut source)
    return choice([(_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e_U3d)(  #140 (line in Coconut source)
        _end_of_line, _push), _set(at_beginning=True)), _text()), (_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e)(  #141 (line in Coconut source)
        try_(string(start)), _tag()), _after_tag), (_coconut_op_U3e_U3e_U3e)(  #142 (line in Coconut source)
        eof, _finish()), (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e_U3d)(  #143 (line in Coconut source)
        anyChar, _push), _text())])  #144 (line in Coconut source)



@do  #148 (line in Coconut source)
@_coconut_lazy_annotated  #149 (line in Coconut source)
async def _line() -> Parser[STree]:  #149 (line in Coconut source)
    state: MustacheState = await getState  #150 (line in Coconut source)
    start, _ = state.delimiters  #151 (line in Coconut source)
    indentation = "".join(await _blanks)  #152 (line in Coconut source)
    return choice([(_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e)(  #153 (line in Coconut source)
        try_(string(start)), _tag()),  #154 (line in Coconut source)
            (lambda tag: (_coconut_op_U3c_U7c_U3e)(_alone(indentation, tag), _not_alone(indentation, tag))))  #155 (line in Coconut source)
        , (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(  #156 (line in Coconut source)
        eof, _push(indentation)), _finish()), (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(  #157 (line in Coconut source)
        _push(indentation), _set(at_beginning=False)), _text())])  #158 (line in Coconut source)



if TYPE_CHECKING:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def _alone(indentation: str, tag: _Tag) -> Parser[STree]:  #162 (line in Coconut source)
        """What comes after a tag that has a line of its own, which leaves nothing of that line."""  #162 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Partial, 'Partial', 2)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        if _coconut.isinstance(tag, _Tagged) and _coconut.isinstance(tag.node, Partial) and _coconut.bool():  #165 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Partial)(tag.node))[1]  #165 (line in Coconut source)
            return (_coconut_op_U3e_U3e_U3e)(_nothing_else, _after_tag(_Tagged(Partial(Just(indentation), name))))  #166 (line in Coconut source)
        if _coconut.isinstance(tag, _Tagged):  #167 (line in Coconut source)
            return parserFail("not alone")  #167 (line in Coconut source)
        return (_coconut_op_U3e_U3e_U3e)(_nothing_else, _after_tag(tag))  #168 (line in Coconut source)


else:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    @_coconut_match_params('0 indentation, tag', {"indentation": 'str', "tag": '_Tag', "return": 'Parser[STree]'})  #162 (line in Coconut source)
    def _alone(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
        """What comes after a tag that has a line of its own, which leaves nothing of that line."""  #162 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        if not _coconut_match_check_0:  #165 (line in Coconut source)
            if not TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], _Tagged)) if _coconut_match_args_len == 2 else False  #165 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #165 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("indentation" not in _coconut_match_kwargs):  #165 (line in Coconut source)
                    _coconut_match_set_name_indentation = _coconut_match_args[0]  #165 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #165 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, _Tagged)):  #165 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Tagged and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _Tagged, '_Tagged', 1)  #165 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #165 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #165 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, Partial if TYPE_CHECKING or _coconut_type(Partial) is _coconut_type else _coconut_checkable(Partial)):  #165 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Partial, 'Partial', 2)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #165 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_3[1]  #165 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                                        _coconut_match_check_0 = True  #165 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #165 (line in Coconut source)
                                    _coconut_match_check_0 = None  #165 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_2, Partial, 'Partial', 2, ())  #165 (line in Coconut source)
                if _coconut_match_check_0:  #165 (line in Coconut source)
                    indentation = _coconut_match_set_name_indentation  #165 (line in Coconut source)
                    name = _coconut_match_set_name_name  #165 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e))(_nothing_else, _after_tag(_Tagged(Partial(Just(indentation), name))))  #166 (line in Coconut source)

        if not _coconut_match_check_0:  #167 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #167 (line in Coconut source)
                if _coconut_match_args_len == 2:  #167 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #167 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, _Tagged)):  #167 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Tagged and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, _Tagged, '_Tagged', 1)  #167 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #167 (line in Coconut source)
                            if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                _coconut_match_check_0 = True  #167 (line in Coconut source)
                if _coconut_match_check_0:  #167 (line in Coconut source)

                    return _coconut_tail_call_of(parserFail)("not alone")  #167 (line in Coconut source)

        if not _coconut_match_check_0:  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #168 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_6  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #168 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e))(_nothing_else, _after_tag(tag))  #168 (line in Coconut source)



        if not _coconut_match_check_0:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alone', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #162 (line in Coconut source)




@_coconut_tco  #171 (line in Coconut source)
def _not_alone(indentation: str, tag: _Tag) -> Parser[STree]:  #171 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e))((_coconut_op_U3e_U3e_U3e)(_push(indentation), _set(at_beginning=False)), _after_tag(tag))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_alone)  #171 (line in Coconut source)


_nothing_else: Parser[Unit] = (_coconut_op_U3e_U3e_U3e)(try_((_coconut_op_U3e_U3e_U3e)(skipMany(oneOf(" \t")), ((_coconut_op_U3c_U7c_U3e)(eof, void(_end_of_line))))), _set(  #175 (line in Coconut source)
    at_beginning=True))  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)


@do  #180 (line in Coconut source)
@_coconut_lazy_annotated  #181 (line in Coconut source)
async def _flush() -> Parser[STree]:  #181 (line in Coconut source)
    """The text since the last tag."""  #182 (line in Coconut source)
    state: MustacheState = await getState  #183 (line in Coconut source)
    await _set(text="")  #184 (line in Coconut source)
    return pure([TextBlock(state.text),] if state.text else [])  #185 (line in Coconut source)



@do  #188 (line in Coconut source)
@_coconut_lazy_annotated  #189 (line in Coconut source)
async def _finish() -> Parser[STree]:  #189 (line in Coconut source)
    state: MustacheState = await getState  #190 (line in Coconut source)
    _coconut_case_match_to_0 = state.section  #191 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #192 (line in Coconut source)
    if TYPE_CHECKING:  #192 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #192 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #192 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #192 (line in Coconut source)
            _coconut_case_match_check_0 = True  #192 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #192 (line in Coconut source)
        return _flush()  #193 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #194 (line in Coconut source)
        if TYPE_CHECKING:  #194 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #194 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #194 (line in Coconut source)
            name = _coconut.unmatched  #194 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #194 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #194 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_8[0]  #194 (line in Coconut source)
                _coconut_case_match_check_0 = True  #194 (line in Coconut source)
        if _coconut_case_match_check_0:  #194 (line in Coconut source)
            name = _coconut_match_set_name_name  #194 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #194 (line in Coconut source)
            return parserFail(f"Unclosed section {_named(name)}")  #195 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #191 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #191 (line in Coconut source)
                _coconut.match_already_handled()  #191 (line in Coconut source)
            else:  #191 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #191 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #191 (line in Coconut source)
            assert not _coconut.isinstance(state.section, (_coconut.unhandled_data_type(Nothing, 0)[0] or Nothing, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #191 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    def _named(name: DataIdentifier) -> str:  #198 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #198 (line in Coconut source)
            if _coconut.isinstance(name, _coconut.unhandled_data_type(NamedData, 1)[0] or NamedData) or _coconut.isinstance(name, _coconut.unhandled_data_type(Implicit, 0)[0] or Implicit):  #198 (line in Coconut source)
                pass  #198 (line in Coconut source)
            else:  #198 (line in Coconut source)
                _coconut.match_must_be_total(name)  #198 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NamedData, 'NamedData', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Implicit, 'Implicit', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        if _coconut.isinstance(name, NamedData):  #200 (line in Coconut source)
            keys = _coconut.data_fields_tuple(_coconut.fields_of(NamedData)(name))[0]  #200 (line in Coconut source)
            return '"' + nestingSeparator.join(keys) + '"'  #200 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Implicit, _coconut.typing.cast(Implicit, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #201 (line in Coconut source)
        if _coconut.is_instance(name, _coconut_case_instance_0):  #201 (line in Coconut source)
            return f'"{nestingSeparator}"'  #201 (line in Coconut source)


        raise _coconut.NotImplementedError  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'DataIdentifier', "return": 'str'})  #198 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        if not _coconut_match_check_1:  #200 (line in Coconut source)
            if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, NamedData if TYPE_CHECKING or _coconut_type(NamedData) is _coconut_type else _coconut_checkable(NamedData)):  #200 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, NamedData, 'NamedData', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_keys = _coconut_match_temp_10[0]  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_1 = True  #200 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #200 (line in Coconut source)
                        _coconut_match_check_1 = None  #200 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, NamedData, 'NamedData', 1, ())  #200 (line in Coconut source)
            if _coconut_match_check_1:  #200 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #200 (line in Coconut source)

                return '"' + nestingSeparator.join(keys) + '"'  #200 (line in Coconut source)

        if not _coconut_match_check_1:  #201 (line in Coconut source)
            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Implicit if TYPE_CHECKING or _coconut_type(Implicit) is _coconut_type else _coconut_checkable(Implicit)):  #201 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Implicit, 'Implicit', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_1 = True  #201 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #201 (line in Coconut source)
                        _coconut_match_check_1 = None  #201 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Implicit, 'Implicit', 0, ())  #201 (line in Coconut source)
            if _coconut_match_check_1:  #201 (line in Coconut source)

                return f'"{nestingSeparator}"'  #201 (line in Coconut source)



        if not _coconut_match_check_1:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #198 (line in Coconut source)




if TYPE_CHECKING:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    def _after_tag(tag: _Tag) -> Parser[STree]:  #204 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #204 (line in Coconut source)
            if _coconut.isinstance(tag, _Begin) or _coconut.isinstance(tag, _End) or _coconut.isinstance(tag, _Tagged) or _coconut.isinstance(tag, _Handled):  #204 (line in Coconut source)
                pass  #204 (line in Coconut source)
            else:  #204 (line in Coconut source)
                _coconut.match_must_be_total(tag)  #204 (line in Coconut source)
        if _coconut.isinstance(tag, _Begin):  #206 (line in Coconut source)
            inverted = tag.inverted  #206 (line in Coconut source)
            _coconut_case_name_0 = tag.name  #206 (line in Coconut source)
            return _section(  #206 (line in Coconut source)
                InvertedSection if inverted else Section, _coconut_case_name_0)  #207 (line in Coconut source)
        if _coconut.isinstance(tag, _End):  #209 (line in Coconut source)
            _coconut_case_name_1 = tag.name  #209 (line in Coconut source)
            @_coconut_tco  #209 (line in Coconut source)
            def _coconut_lambda_2(s: MustacheState):  #210 (line in Coconut source)
                return _coconut_tail_call_of(_end_section)(_coconut_case_name_1, s.section)  #210 (line in Coconut source)
            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None,  #209 (line in Coconut source)
                lambda: {"MustacheState": lambda: MustacheState})  #210 (line in Coconut source)



            return (_coconut_op_U3e_U3e_U3e_U3d)(getState, (_coconut_lambda_2))  #209 (line in Coconut source)
        if _coconut.isinstance(tag, _Tagged):  #212 (line in Coconut source)
            node = tag.node  #212 (line in Coconut source)
            return _with_node(node)  #212 (line in Coconut source)
        if _coconut.isinstance(tag, _Handled):  #213 (line in Coconut source)
            return _text()  #213 (line in Coconut source)


        raise _coconut.NotImplementedError  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    @_coconut_match_params('1 tag', {"tag": '_Tag', "return": 'Parser[STree]'})  #204 (line in Coconut source)
    def _after_tag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
        if not _coconut_match_check_2:  #206 (line in Coconut source)
            if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, _Begin):  #206 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Begin and _coconut.len(_coconut_match_temp_13) == 2 else _coconut_match_data_fields(_coconut_match_temp_13, _Begin, '_Begin', 2)  #206 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #206 (line in Coconut source)
                        _coconut_match_set_name_inverted = _coconut_match_temp_14[0]  #206 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_14[1]  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_2 = True  #206 (line in Coconut source)
            if _coconut_match_check_2:  #206 (line in Coconut source)
                inverted = _coconut_match_set_name_inverted  #206 (line in Coconut source)
                name = _coconut_match_set_name_name  #206 (line in Coconut source)

                return _coconut_tail_call_of(_section)(  #206 (line in Coconut source)
                    InvertedSection if inverted else Section, name)  #207 (line in Coconut source)

        if not _coconut_match_check_2:  #209 (line in Coconut source)
            if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _End):  #209 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _End and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, _End, '_End', 1)  #209 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_16[0]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_2 = True  #209 (line in Coconut source)
            if _coconut_match_check_2:  #209 (line in Coconut source)
                name = _coconut_match_set_name_name  #209 (line in Coconut source)

                @_coconut_tco  #209 (line in Coconut source)
                def _coconut_lambda_2(s: MustacheState):  #210 (line in Coconut source)
                    return _coconut_tail_call_of(_end_section)(name, s.section)  #210 (line in Coconut source)
                if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None,  #209 (line in Coconut source)
                    lambda: {"MustacheState": lambda: MustacheState})  #210 (line in Coconut source)



                return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(getState, (_coconut_lambda_2))  #209 (line in Coconut source)

        if not _coconut_match_check_2:  #212 (line in Coconut source)
            if _coconut_match_args_len == 1:  #212 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, _Tagged):  #212 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Tagged and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, _Tagged, '_Tagged', 1)  #212 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_node = _coconut_match_temp_18[0]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_2 = True  #212 (line in Coconut source)
            if _coconut_match_check_2:  #212 (line in Coconut source)
                node = _coconut_match_set_name_node  #212 (line in Coconut source)

                return _coconut_tail_call_of(_with_node)(node)  #212 (line in Coconut source)

        if not _coconut_match_check_2:  #213 (line in Coconut source)
            if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, _Handled):  #213 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Handled and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, _Handled, '_Handled', 0)  #213 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_2 = True  #213 (line in Coconut source)
            if _coconut_match_check_2:  #213 (line in Coconut source)

                return _coconut_tail_call_of(_text)()  #213 (line in Coconut source)



        if _coconut_match_check_2 is False:  #204 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_tag', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)




@do  #216 (line in Coconut source)
@_coconut_lazy_annotated  #217 (line in Coconut source)
async def _with_node(node: Node) -> Parser[STree]:  #217 (line in Coconut source)
    before = await _flush()  #218 (line in Coconut source)
    after = await _text()  #219 (line in Coconut source)
    return pure([*before, node, *after])  #220 (line in Coconut source)



@do  #223 (line in Coconut source)
@_coconut_lazy_annotated  #224 (line in Coconut source)
async def _section(make: T.Any, name: DataIdentifier) -> Parser[STree]:  #224 (line in Coconut source)
    before = await _flush()  #225 (line in Coconut source)
    state: MustacheState = await getState  #226 (line in Coconut source)
    await _set(section=Just(name))  #227 (line in Coconut source)
    inside = await _text()  #228 (line in Coconut source)
    await _set(section=state.section)  #229 (line in Coconut source)
    after = await _text()  #230 (line in Coconut source)
    return pure([*before, make(name, inside), *after])  #231 (line in Coconut source)



if TYPE_CHECKING:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    def _end_section(name: DataIdentifier, expected: Maybe[DataIdentifier]) -> Parser[STree]:  #234 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #234 (line in Coconut source)
            if _coconut.isinstance(expected, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(expected, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #234 (line in Coconut source)
                pass  #234 (line in Coconut source)
            else:  #234 (line in Coconut source)
                _coconut.match_must_be_total(expected)  #234 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        if _coconut.isinstance(expected, Just):  #236 (line in Coconut source)
            _coconut_case_expected_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(expected))[0]  #236 (line in Coconut source)
            if name == _coconut_case_expected_0:  #236 (line in Coconut source)
                return _flush()  #236 (line in Coconut source)
        if _coconut.isinstance(expected, Just):  #237 (line in Coconut source)
            _coconut_case_expected_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(expected))[0]  #237 (line in Coconut source)
            return parserFail(  #238 (line in Coconut source)
                f"Expected closing sequence for {_named(_coconut_case_expected_1)} got {_named(name)}.")  #239 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #241 (line in Coconut source)
        if _coconut.is_instance(expected, _coconut_case_instance_1):  #241 (line in Coconut source)
            return parserFail(  #242 (line in Coconut source)
                f"Encountered closing sequence for {_named(name)} which has never been opened.")  #243 (line in Coconut source)


        raise _coconut.NotImplementedError  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    @_coconut_match_params('2 name, expected', {"name": 'DataIdentifier', "expected": 'Maybe[DataIdentifier]', "return": 'Parser[STree]'})  #234 (line in Coconut source)
    def _end_section(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
        if not TYPE_CHECKING:  #234 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_sentinel  #234 (line in Coconut source)
        if not _coconut_match_check_3:  #236 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #236 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #236 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_22, Just, 'Just', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #236 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_21[0]  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_3 = True  #236 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #236 (line in Coconut source)
                        _coconut_match_check_3 = None  #236 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_22, Just, 'Just', 1, ())  #236 (line in Coconut source)
            if _coconut_match_check_3:  #236 (line in Coconut source)
                name = _coconut_match_set_name_name  #236 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #236 (line in Coconut source)
                if name == expected:  #236 (line in Coconut source)

                    return _coconut_tail_call_of(_flush)()  #236 (line in Coconut source)
                else:  #236 (line in Coconut source)
                    _coconut_match_check_3 = False  #236 (line in Coconut source)

        if not _coconut_match_check_3:  #237 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #237 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #237 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #237 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_21 is _coconut_match_temp_23 or _coconut.isinstance(_coconut_match_temp_23, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #237 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_21 is not _coconut_match_temp_23 else _coconut_match_temp_23  # type: _coconut_matched_fields  #237 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #237 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_24[0]  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_3 = True  #237 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #237 (line in Coconut source)
                        _coconut_match_check_3 = None  #237 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_23, Just, 'Just', 1, ())  #237 (line in Coconut source)
            if _coconut_match_check_3:  #237 (line in Coconut source)
                name = _coconut_match_set_name_name  #237 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #237 (line in Coconut source)

                return _coconut_tail_call_of(parserFail)(  #238 (line in Coconut source)
                    f"Expected closing sequence for {_named(expected)} got {_named(name)}.")  #239 (line in Coconut source)

        if not _coconut_match_check_3:  #241 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #241 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #241 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #241 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_3 = True  #241 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #241 (line in Coconut source)
                        _coconut_match_check_3 = None  #241 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_25, Nothing, 'Nothing', 0, ())  #241 (line in Coconut source)
            if _coconut_match_check_3:  #241 (line in Coconut source)
                name = _coconut_match_set_name_name  #241 (line in Coconut source)

                return _coconut_tail_call_of(parserFail)(  #242 (line in Coconut source)
                    f"Encountered closing sequence for {_named(name)} which has never been opened.")  #243 (line in Coconut source)



        if not _coconut_match_check_3:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _end_section', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #234 (line in Coconut source)




@do  #247 (line in Coconut source)
@_coconut_lazy_annotated  #248 (line in Coconut source)
async def _tag() -> Parser[_Tag]:  #248 (line in Coconut source)
    """The rest of a tag, after its start."""  #249 (line in Coconut source)
    state: MustacheState = await getState  #250 (line in Coconut source)
    _, end = state.delimiters  #251 (line in Coconut source)
    tagged = lambda escaped: lambda name: _Tagged(Variable(escaped, name))  #252 (line in Coconut source)
    tags: T.List[Parsec[T.Any]] = [(_coconut_op_U3e_U3e_U3e)(  #253 (line in Coconut source)
        char(sectionBegin), ((_coconut_op_U3c_U24_U3e)(_coconut_partial(_Begin, False), _identifier()))), (_coconut_op_U3e_U3e_U3e)(  #254 (line in Coconut source)
        char(sectionEnd), ((_coconut_op_U3c_U24_U3e)(_End, _identifier()))), (_coconut_op_U3e_U3e_U3e)(  #255 (line in Coconut source)
        char(unescape1), ((_coconut_op_U3c_U24_U3e)(tagged(False), _identifier()))), (_coconut_op_U3e_U3e_U3e)(  #256 (line in Coconut source)
        char(unescape2[0]), ((_coconut_op_U3c_U24_U3e)(tagged(False), _identifier(unescape2[1])))), (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(  #257 (line in Coconut source)
        char(">"), spaces), ((_coconut_op_U3c_U24_U3e)(  #258 (line in Coconut source)
            _partial, manyTill(noneOf(end), try_((_coconut_op_U3e_U3e_U3e)(spaces, string(end)))))))  #259 (line in Coconut source)
        , (_coconut_op_U3e_U3e_U3e)(  #260 (line in Coconut source)
        char(delimiterChange), _change_delimiters(end)), (_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e)(  #261 (line in Coconut source)
        char(invertedSectionBegin), _identifier()), _inverted), (_coconut_op_U3e_U3e_U3e)((_coconut_op_U3e_U3e_U3e)(  #262 (line in Coconut source)
        char("!"), manyTill(anyChar, try_(string(end)))), pure(_Handled())), (_coconut_op_U3c_U24_U3e)(  #263 (line in Coconut source)
        tagged(True), _identifier())]  #264 (line in Coconut source)
    return choice(tags)  #266 (line in Coconut source)



def _partial(name: _coconut.typing.Sequence[str]) -> _Tag:  #269 (line in Coconut source)
    return _Tagged(Partial(nothing, "".join(name)))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_partial)  #269 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def _inverted(name: DataIdentifier) -> Parser[_Tag]:  #272 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #272 (line in Coconut source)
            if _coconut.isinstance(name, _coconut.unhandled_data_type(NamedData, 1)[0] or NamedData) or _coconut.isinstance(name, _coconut.unhandled_data_type(Implicit, 0)[0] or Implicit):  #272 (line in Coconut source)
                pass  #272 (line in Coconut source)
            else:  #272 (line in Coconut source)
                _coconut.match_must_be_total(name)  #272 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, NamedData, 'NamedData', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Implicit, 'Implicit', 0)  # type: _coconut_matched_fields  #275 (line in Coconut source)
        if _coconut.isinstance(name, NamedData):  #274 (line in Coconut source)
            _coconut_case_name_2 = name  #274 (line in Coconut source)
            return pure(_Begin(True, _coconut_case_name_2))  #274 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Implicit, _coconut.typing.cast(Implicit, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #275 (line in Coconut source)
        if _coconut.is_instance(name, _coconut_case_instance_2):  #275 (line in Coconut source)
            return parserFail("Inverted Sections can not be implicit.")  #275 (line in Coconut source)


        raise _coconut.NotImplementedError  #272 (line in Coconut source)
else:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'DataIdentifier', "return": 'Parser[_Tag]'})  #272 (line in Coconut source)
    def _inverted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #272 (line in Coconut source)
        if not _coconut_match_check_4:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, NamedData if TYPE_CHECKING or _coconut_type(NamedData) is _coconut_type else _coconut_checkable(NamedData)):  #274 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_27  #274 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, NamedData, 'NamedData', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_4 = True  #274 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #274 (line in Coconut source)
                        _coconut_match_check_4 = None  #274 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_27, NamedData, 'NamedData', 1, ())  #274 (line in Coconut source)
            if _coconut_match_check_4:  #274 (line in Coconut source)
                name = _coconut_match_set_name_name  #274 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_Begin(True, name))  #274 (line in Coconut source)

        if not _coconut_match_check_4:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 1:  #275 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Implicit if TYPE_CHECKING or _coconut_type(Implicit) is _coconut_type else _coconut_checkable(Implicit)):  #275 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Implicit, 'Implicit', 0)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_4 = True  #275 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #275 (line in Coconut source)
                        _coconut_match_check_4 = None  #275 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_29, Implicit, 'Implicit', 0, ())  #275 (line in Coconut source)
            if _coconut_match_check_4:  #275 (line in Coconut source)

                return _coconut_tail_call_of(parserFail)("Inverted Sections can not be implicit.")  #275 (line in Coconut source)



        if not _coconut_match_check_4:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inverted', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #272 (line in Coconut source)




_delimiter_char: Parser[str] = satisfy(  #278 (line in Coconut source)
    lambda c: not (isSpace(c) or isAlphaNum(c) or c == nestingSeparator))  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #278 (line in Coconut source)


@do  #283 (line in Coconut source)
@_coconut_lazy_annotated  #284 (line in Coconut source)
async def _change_delimiters(end: str) -> Parser[_Tag]:  #284 (line in Coconut source)
    await spaces  #285 (line in Coconut source)
    start = await manyTill(_delimiter_char, space)  #286 (line in Coconut source)
    await spaces  #287 (line in Coconut source)
    new_end = await manyTill(  #288 (line in Coconut source)
        _delimiter_char, try_((_coconut_op_U3e_U3e_U3e)(spaces, string(delimiterChange + end))))  #289 (line in Coconut source)
    if not (start and new_end):  #291 (line in Coconut source)
        return parserFail("Tags must contain more than 0 characters")  #292 (line in Coconut source)
    await _set(delimiters=("".join(start), "".join(new_end)))  #293 (line in Coconut source)
    return pure(_Handled())  #294 (line in Coconut source)



@do  #297 (line in Coconut source)
@_coconut_lazy_annotated  #298 (line in Coconut source)
async def _identifier(before_end: str="") -> Parser[DataIdentifier]:  #298 (line in Coconut source)
    """What a tag is about, up to its end."""  #299 (line in Coconut source)
    state: MustacheState = await getState  #300 (line in Coconut source)
    start, end = state.delimiters  #301 (line in Coconut source)
    finish = (_coconut_op_U3e_U3e_U3e)(spaces, string(before_end + end))  #302 (line in Coconut source)
    await spaces  #303 (line in Coconut source)
    return (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3e_U3e_U3e)(try_((_coconut_op_U3e_U3e_U3e)(char(nestingSeparator), finish)), pure(Implicit()))), ((_coconut_op_U3c_U24_U3e)(  #304 (line in Coconut source)
        NamedData, _keys(noneOf(nestingSeparator + start + end), finish))))  #305 (line in Coconut source)



@do  #309 (line in Coconut source)
@_coconut_lazy_annotated  #310 (line in Coconut source)
async def _keys(key_char: Parser[str], finish: Parser[str]) -> Parser[T.List[str]]:  #310 (line in Coconut source)
    stop = (_coconut_op_U3c_U7c_U3e)(try_(void(finish)), void(char(nestingSeparator)))  #311 (line in Coconut source)
    key = await manyTill(key_char, lookAhead(stop))  #312 (line in Coconut source)
    others = await (  #313 (line in Coconut source)
        (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3e_U3e_U3e)(char(nestingSeparator), _keys(key_char, finish))), ((_coconut_op_U3e_U3e_U3e)(finish, pure([])))))  #314 (line in Coconut source)
    return pure(["".join(key), *others])  #316 (line in Coconut source)



__all__ = [  #319 (line in Coconut source)
    "sectionBegin",  #320 (line in Coconut source)
    "sectionEnd",  #321 (line in Coconut source)
    "invertedSectionBegin",  #322 (line in Coconut source)
    "unescape2",  #323 (line in Coconut source)
    "unescape1",  #324 (line in Coconut source)
    "delimiterChange",  #325 (line in Coconut source)
    "nestingSeparator",  #326 (line in Coconut source)
    "MustacheConf",  #327 (line in Coconut source)
    "defaultConf",  #328 (line in Coconut source)
    "MustacheState",  #329 (line in Coconut source)
    "parse",  #330 (line in Coconut source)
    "parseWithConf",  #331 (line in Coconut source)
    "Parser"]  #332 (line in Coconut source)
