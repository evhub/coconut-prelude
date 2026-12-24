#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x11076e29

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../../prelude-source/Text/XML/Stream/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.XML.Stream.Internal: how events are read and written, for Parse and Render.

Both directions are step functions, from a state and an input (or None at the end) to a new
state and some outputs. They take the end twice, so that one that finds something wrong there
can give what comes before that first. So the same functions can run in a conduit, and over a
document that's all there, which is faster.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import re as _re  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)
from functools import lru_cache as _lru_cache  #12 (line in Coconut source)
from functools import partial as _partial  #12 (line in Coconut source)

from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import ParseError  #15 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import Position  #15 (line in Coconut source)
from prelude.Data.Conduit.Attoparsec import PositionRange  #15 (line in Coconut source)
from prelude.Data.XML.Types import Content  #16 (line in Coconut source)
from prelude.Data.XML.Types import ContentEntity  #16 (line in Coconut source)
from prelude.Data.XML.Types import ContentText  #16 (line in Coconut source)
from prelude.Data.XML.Types import Event  #16 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginDocument  #16 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginDoctype  #16 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginElement  #16 (line in Coconut source)
from prelude.Data.XML.Types import EventCDATA  #16 (line in Coconut source)
from prelude.Data.XML.Types import EventComment  #16 (line in Coconut source)
from prelude.Data.XML.Types import EventContent  #16 (line in Coconut source)
from prelude.Data.XML.Types import EventEndDoctype  #16 (line in Coconut source)
from prelude.Data.XML.Types import EventEndDocument  #16 (line in Coconut source)
from prelude.Data.XML.Types import EventEndElement  #16 (line in Coconut source)
from prelude.Data.XML.Types import EventInstruction  #16 (line in Coconut source)
from prelude.Data.XML.Types import ExternalID  #16 (line in Coconut source)
from prelude.Data.XML.Types import Instruction  #16 (line in Coconut source)
from prelude.Data.XML.Types import Name  #16 (line in Coconut source)
from prelude.Data.XML.Types import PublicID  #16 (line in Coconut source)
from prelude.Data.XML.Types import SystemID  #16 (line in Coconut source)
from prelude.Data.XML.Types import _flat  #16 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    _Step = _coconut.TypeAliasType("_Step", '(_coconut.typing.Tuple[T.Any, _coconut.typing.Iterable[T.Any]])')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _Step = _coconut_type_alias('_Step', '(_coconut.typing.Tuple[T.Any, _coconut.typing.Iterable[T.Any]])', _coconut.globals())  #40 (line in Coconut source)



def _transduce(step: _coconut.typing.Callable[[T.Any, T.Any], _Step], state: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #43 (line in Coconut source)
    """All the outputs, for inputs that are all there."""  #44 (line in Coconut source)
    return flatten(map(_coconut.operator.itemgetter((1)), scan(lambda at, x: step(at[0], x), _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: xs), lambda: [None, None]))), (state, ()))))  #45 (line in Coconut source)


# Settings for reading:


#: type DecodeEntities = Text -> Content
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transduce)  #43 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    DecodeEntities = _coconut.TypeAliasType("DecodeEntities", '_coconut.typing.Callable[[str], Content]')  # type: _coconut.typing.TypeAlias  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    DecodeEntities = _coconut_type_alias('DecodeEntities', '_coconut.typing.Callable[[str], Content]', _coconut.globals())  #52 (line in Coconut source)

#: type DecodeIllegalCharacters = Int -> Maybe Char
if TYPE_CHECKING:  #54 (line in Coconut source)
    DecodeIllegalCharacters = _coconut.TypeAliasType("DecodeIllegalCharacters", '_coconut.typing.Callable[[int], Maybe[str]]')  # type: _coconut.typing.TypeAlias  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    DecodeIllegalCharacters = _coconut_type_alias('DecodeIllegalCharacters', '_coconut.typing.Callable[[int], Maybe[str]]', _coconut.globals())  #54 (line in Coconut source)



class ParseSettings(_coconut.typing.NamedTuple("ParseSettings", [("psDecodeEntities", 'DecodeEntities'), ("psRetainNamespaces", 'bool'), ("psDecodeIllegalCharacters", 'DecodeIllegalCharacters'), ("psEntityExpansionSizeLimit", 'int'), ("psIgnoreInternalEntityDeclarations", 'bool')])):  #57 (line in Coconut source)
    """
    data ParseSettings = ParseSettings {psDecodeEntities :: DecodeEntities, psRetainNamespaces :: Bool, psDecodeIllegalCharacters :: DecodeIllegalCharacters, psEntityExpansionSizeLimit :: Int, psIgnoreInternalEntityDeclarations :: Bool}
    -- what to do with entities other than XML's own; whether to keep xmlns
    --  attributes; what character to have for a reference to one that XML
    --  doesn't allow; how large what an entity stands for can be, since the
    --  entities in it could make it as large as they like; and whether not
    --  to use the entities that a document declares
    """  #71 (line in Coconut source)


# Tokens:


    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('psDecodeEntities', 'psRetainNamespaces', 'psDecodeIllegalCharacters', 'psEntityExpansionSizeLimit', 'psIgnoreInternalEntityDeclarations')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        psDecodeEntities: DecodeEntities  #57 (line in Coconut source)
        psRetainNamespaces: bool  #57 (line in Coconut source)
        psDecodeIllegalCharacters: DecodeIllegalCharacters  #57 (line in Coconut source)
        psEntityExpansionSizeLimit: int  #57 (line in Coconut source)
        psIgnoreInternalEntityDeclarations: bool  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (psDecodeEntities, psRetainNamespaces, psDecodeIllegalCharacters, psEntityExpansionSizeLimit, psIgnoreInternalEntityDeclarations,) = _coconut.data_field_getters(5)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    def __new__(cls,  #57 (line in Coconut source)
        psDecodeEntities: DecodeEntities=ContentEntity,  #58 (line in Coconut source)
        psRetainNamespaces: bool=False,  #59 (line in Coconut source)
        psDecodeIllegalCharacters: DecodeIllegalCharacters=const(nothing),  #60 (line in Coconut source)
        psEntityExpansionSizeLimit: int=8192,  #61 (line in Coconut source)
        psIgnoreInternalEntityDeclarations: bool=False):  #62 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (psDecodeEntities, psRetainNamespaces, psDecodeIllegalCharacters, psEntityExpansionSizeLimit, psIgnoreInternalEntityDeclarations))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #57 (line in Coconut source)
        _field_defaults = {"psDecodeEntities": __new__.__defaults__[0], "psRetainNamespaces": __new__.__defaults__[1], "psDecodeIllegalCharacters": __new__.__defaults__[2], "psEntityExpansionSizeLimit": __new__.__defaults__[3], "psIgnoreInternalEntityDeclarations": __new__.__defaults__[4]}  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('psDecodeEntities', 'psRetainNamespaces', 'psDecodeIllegalCharacters', 'psEntityExpansionSizeLimit', 'psIgnoreInternalEntityDeclarations'))  #57 (line in Coconut source)

if TYPE_CHECKING:  #77 (line in Coconut source)
    _TName = _coconut.TypeAliasType("_TName", '(_coconut.typing.Tuple[str, str])')  # type: _coconut.typing.TypeAlias  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    _TName = _coconut_type_alias('_TName', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #77 (line in Coconut source)

if TYPE_CHECKING:  #78 (line in Coconut source)
    _TAttribute = _coconut.TypeAliasType("_TAttribute", '(_coconut.typing.Tuple[_TName, T.List[Content]])')  # type: _coconut.typing.TypeAlias  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _TAttribute = _coconut_type_alias('_TAttribute', '(_coconut.typing.Tuple[_TName, T.List[Content]])', _coconut.globals())  #78 (line in Coconut source)



class _coconut_union_Token(_coconut.union_base):  #81 (line in Coconut source)
    """What a document is written as. A name is a prefix (or "") and the rest."""  #82 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TokenXMLDeclaration], _coconut.typing.Type[TokenInstruction], _coconut.typing.Type[TokenBeginElement], _coconut.typing.Type[TokenEndElement], _coconut.typing.Type[TokenContent], _coconut.typing.Type[TokenComment], _coconut.typing.Type[TokenDoctype], _coconut.typing.Type[TokenCDATA]], ...]]'  #81 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Token]]'  #81 (line in Coconut source)
    else:  #81 (line in Coconut source)
        _coconut_union_variants = ('TokenXMLDeclaration', 'TokenInstruction', 'TokenBeginElement', 'TokenEndElement', 'TokenContent', 'TokenComment', 'TokenDoctype', 'TokenCDATA')  #81 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Token'))(_coconut_union_Token)  #81 (line in Coconut source)
class TokenXMLDeclaration(_coconut_union_Token, _coconut.typing.NamedTuple("TokenXMLDeclaration", [("attributes", 'T.List[_TAttribute]')]), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('attributes',)  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        attributes: T.List[_TAttribute]  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attributes,) = _coconut.data_field_getters(1)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attributes',))  #83 (line in Coconut source)
class TokenInstruction(_coconut_union_Token, _coconut.typing.NamedTuple("TokenInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('instruction',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        instruction: Instruction  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #84 (line in Coconut source)
class TokenBeginElement(_coconut_union_Token, _coconut.typing.NamedTuple("TokenBeginElement", [("name", '_TName'), ("attributes", 'T.List[_TAttribute]'), ("closed", 'bool'), ("indent", 'int')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('name', 'attributes', 'closed', 'indent')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        name: _TName  #85 (line in Coconut source)
        attributes: T.List[_TAttribute]  #85 (line in Coconut source)
        closed: bool  #85 (line in Coconut source)
        indent: int  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes, closed, indent,) = _coconut.data_field_getters(4)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes', 'closed', 'indent'))  #85 (line in Coconut source)
class TokenEndElement(_coconut_union_Token, _coconut.typing.NamedTuple("TokenEndElement", [("name", '_TName')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('name',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        name: _TName  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #91 (line in Coconut source)
class TokenContent(_coconut_union_Token, _coconut.typing.NamedTuple("TokenContent", [("content", 'Content')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('content',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        content: Content  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #92 (line in Coconut source)
class TokenComment(_coconut_union_Token, _coconut.typing.NamedTuple("TokenComment", [("text", 'str')]), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('text',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        text: str  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #93 (line in Coconut source)
class TokenDoctype(_coconut_union_Token, _coconut.typing.NamedTuple("TokenDoctype", [("name", 'str'), ("external", 'Maybe[ExternalID]'), ("entities", 'T.List[(_coconut.typing.Tuple[str, str])]')]), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('name', 'external', 'entities')  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        name: str  #94 (line in Coconut source)
        external: Maybe[ExternalID]  #94 (line in Coconut source)
        entities: T.List[(_coconut.typing.Tuple[str, str])]  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, external, entities,) = _coconut.data_field_getters(3)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'external', 'entities'))  #94 (line in Coconut source)
class TokenCDATA(_coconut_union_Token, _coconut.typing.NamedTuple("TokenCDATA", [("text", 'str')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('text',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        text: str  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #99 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    Token = TokenXMLDeclaration | TokenInstruction | TokenBeginElement | TokenEndElement | TokenContent | TokenComment | TokenDoctype | TokenCDATA  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _coconut_union_Token.__union_variants__ = (TokenXMLDeclaration, TokenInstruction, TokenBeginElement, TokenEndElement, TokenContent, TokenComment, TokenDoctype, TokenCDATA)  #81 (line in Coconut source)
    _coconut_union_Token.__union__ = _coconut_union_Token  #81 (line in Coconut source)
    Token = _coconut_union_Token  #81 (line in Coconut source)

class _Malformed(Exception):  #102 (line in Coconut source)
    """What was expected at an index (this exception's arguments)."""  #103 (line in Coconut source)


_S = r"[ \t\r\n]*"  #106 (line in Coconut source)
_IDENT = r"[^&<>:?=\"'/;#\[\] \t\r\n]+"  #107 (line in Coconut source)
_NAME = f"{_IDENT}(?::{_IDENT})?"  #108 (line in Coconut source)
_QUOTED = r"""(?:"[^"]*"|'[^']*')"""  #109 (line in Coconut source)
_ATTRIBUTE = fr"""{_S}({_NAME}){_S}={_S}(?:"([^"<]*)"|'([^'<]*)')"""  #110 (line in Coconut source)
_ATTRIBUTES = fr"""((?:{_S}{_NAME}{_S}={_S}(?:"[^"<]*"|'[^'<]*'))*){_S}"""  #111 (line in Coconut source)
_DECLARATION = r"""<!--(?s:.*?)-->|<(?!!--)(?:[^\]<>"']|"[^"]*"|'[^']*')*>|[^\]<>]"""  #112 (line in Coconut source)
_ENTITY = fr"<!ENTITY{_S}(%{_S})?({_IDENT}){_S}({_QUOTED}){_S}>"  #113 (line in Coconut source)

_find_attributes = _re.compile(_ATTRIBUTE).findall  #115 (line in Coconut source)
_find_declared = _re.compile(f"{_ENTITY}|{_DECLARATION}").findall  #116 (line in Coconut source)
_begin = _re.compile(fr"<{_S}({_NAME}){_ATTRIBUTES}(/{_S})?>")  #117 (line in Coconut source)
_end = _re.compile(fr"</{_S}({_NAME}){_S}>")  #118 (line in Coconut source)
_xml_declaration = _re.compile(fr"<\?xml(?={_S}\?|[ \t\r\n]){_ATTRIBUTES}\?>(?:\r?\n)?")  #119 (line in Coconut source)
_instruction = _re.compile(fr"<\?({_IDENT}){_S}((?s:.*?))\?>")  #120 (line in Coconut source)
_comment = _re.compile(r"<!--((?s:.*?))-->")  #121 (line in Coconut source)
_cdata = _re.compile(r"<!\[CDATA\[((?s:.*?))\]\]>")  #122 (line in Coconut source)
_doctype = _re.compile(  #123 (line in Coconut source)
    fr"<!DOCTYPE{_S}({_NAME}){_S}(?:(PUBLIC){_S}({_QUOTED}){_S}({_QUOTED})|(SYSTEM){_S}({_QUOTED}))?{_S}"  #124 (line in Coconut source)
    + fr"(?:\[((?:{_DECLARATION})*)\]{_S})?>(?:\r?\n)?")  #125 (line in Coconut source)
_text = _re.compile(r"[^<&]+")  #127 (line in Coconut source)
_reference = _re.compile(fr"&(?:#x([0-9a-fA-F]+)|#([0-9]+)|({_NAME}));")  #128 (line in Coconut source)
_attribute_content = _re.compile(r"[^&]+|&[^;]*;?")  #129 (line in Coconut source)
# (a tag that hasn't ended yet, as opposed to one that never can)
_unfinished_tag = _re.compile(  #131 (line in Coconut source)
    r"""<(?:[^<>"']|"[^"<]*"|'[^'<]*')*(?:"[^"<]*|'[^'<]*)?\Z""")  #132 (line in Coconut source)
_unfinished_reference = _re.compile(r"&[^; \t\r\n<&]*\Z")  #134 (line in Coconut source)


def _split_name(name: str) -> _TName:  #137 (line in Coconut source)
    prefix, colon, local = name.partition(":")  #138 (line in Coconut source)
    return (prefix, local) if colon else ("", name)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_name)  #137 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _normal(text: str) -> str:  #142 (line in Coconut source)
    """Every end of a line as a newline."""  #143 (line in Coconut source)
    if "\r" in text:  #144 (line in Coconut source)
        return _coconut_tail_call_of(text.replace("\r\n", "\n").replace)("\r", "\n")  #144 (line in Coconut source)
    return text  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal)  #142 (line in Coconut source)


_own_entities = {"lt": "<", "gt": ">", "amp": "&", "quot": '"', "apos": "'"}  #147 (line in Coconut source)


def _is_valid(n: int) -> bool:  #150 (line in Coconut source)
    """Whether XML allows a character."""  #151 (line in Coconut source)
    return (  #152 (line in Coconut source)
        n in (0x9, 0xa, 0xd)  #153 (line in Coconut source)
        or 0x20 <= n <= 0xd7ff  #154 (line in Coconut source)
        or 0xe000 <= n <= 0xfffd  #155 (line in Coconut source)
        or 0x10000 <= n <= 0x10ffff)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_valid)  #150 (line in Coconut source)


def _reference_at(settings: ParseSettings, text: str, i: int) -> (_coconut.typing.Tuple[Content, int]):  #160 (line in Coconut source)
    """What a reference that starts at i stands for, and where it ends."""  #161 (line in Coconut source)
    found = _reference.match(text, i)  #162 (line in Coconut source)
    if not found:  #163 (line in Coconut source)
        raise _Malformed("reference", i)  #164 (line in Coconut source)
    hexadecimal, decimal, entity = found.groups()  #165 (line in Coconut source)
    if entity:  #166 (line in Coconut source)
        content = (  #167 (line in Coconut source)
            ContentText(_own_entities[entity])  #168 (line in Coconut source)
            if entity in _own_entities  #169 (line in Coconut source)
            else settings.psDecodeEntities(entity))  #170 (line in Coconut source)
        return (content, found.end())  #172 (line in Coconut source)
# (a number that's longer than any character's isn't worth reading)
    digits = (hexadecimal or decimal).lstrip("0")  #174 (line in Coconut source)
    n = int(digits or "0", 16 if hexadecimal else 10) if len(digits) < 9 else -1  #175 (line in Coconut source)
    _coconut_case_match_to_0 = Just(chr(n)) if _is_valid(n) else settings.psDecodeIllegalCharacters(n)  #176 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #177 (line in Coconut source)
    if TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut_match_set_name_char = _coconut_sentinel  #177 (line in Coconut source)
        char = _coconut_sentinel  #177 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #177 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #177 (line in Coconut source)
            _coconut_match_set_name_char = _coconut_match_temp_0[0]  #177 (line in Coconut source)
            _coconut_case_match_check_0 = True  #177 (line in Coconut source)
    if _coconut_case_match_check_0:  #177 (line in Coconut source)
        char = _coconut_match_set_name_char  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #177 (line in Coconut source)
        return (ContentText(char), found.end())  #178 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #179 (line in Coconut source)
        raise _Malformed(  #180 (line in Coconut source)
            f"Invalid character from {'hexadecimal' if hexadecimal else 'decimal'} character reference.",  #181 (line in Coconut source)
            i)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference_at)  #160 (line in Coconut source)


def _contents(settings: ParseSettings, value: str, i: int) -> T.List[Content]:  #186 (line in Coconut source)
    """An attribute's value, which starts at i."""  #187 (line in Coconut source)
    return [ContentText(_normal(value)),] if value and "&" not in value else [  #188 (line in Coconut source)
        ContentText(_normal(piece.group())) if piece.group()[0] != "&"  #189 (line in Coconut source)
        else _whole_reference(settings, piece.group(), i)  #190 (line in Coconut source)
        for piece in _attribute_content.finditer(value)]  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #186 (line in Coconut source)


def _whole_reference(settings: ParseSettings, piece: str, i: int) -> Content:  #195 (line in Coconut source)
    try:  #196 (line in Coconut source)
        return _reference_at(settings, piece, 0)[0]  #197 (line in Coconut source)
    except _Malformed as err:  #198 (line in Coconut source)
        raise _Malformed(err.args[0], i) from None  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_reference)  #195 (line in Coconut source)


def _attributes(settings: ParseSettings, text: str, i: int) -> T.List[_TAttribute]:  #202 (line in Coconut source)
    return [  #203 (line in Coconut source)
        (_split_name(name), _contents(settings, double or single, i))  #204 (line in Coconut source)
        for name, double, single in _find_attributes(text)  #205 (line in Coconut source)
        ] if text else []  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes)  #202 (line in Coconut source)


def _declared_entities(subset: _coconut.typing.Optional[str]) -> T.List[(_coconut.typing.Tuple[str, str])]:  #209 (line in Coconut source)
    return [(name, quoted[1:-1])  #210 (line in Coconut source)
        for parameter, name, quoted in _find_declared(subset or "")  #211 (line in Coconut source)
        if name and not parameter]  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declared_entities)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _tag_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #216 (line in Coconut source)
    """The token that starts with a < at i, and where it ends, unless it isn't one."""  #217 (line in Coconut source)
    _coconut_case_match_to_1 = text[i + 1:i + 2]  #218 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #219 (line in Coconut source)
    if TYPE_CHECKING:  #219 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #219 (line in Coconut source)
    if _coconut_case_match_to_1 == "/":  #219 (line in Coconut source)
        _coconut_case_match_check_1 = True  #219 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #219 (line in Coconut source)
        return _coconut_tail_call_of(_found)(  #220 (line in Coconut source)
            _end.match(text, i), lambda found: TokenEndElement(_split_name(found[1])))  #221 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #223 (line in Coconut source)
        if TYPE_CHECKING:  #223 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #223 (line in Coconut source)
        if _coconut_case_match_to_1 == "?":  #223 (line in Coconut source)
            _coconut_case_match_check_1 = True  #223 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #223 (line in Coconut source)
            return _coconut_tail_call_of(_instruction_at)(settings, text, i)  #224 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #225 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #225 (line in Coconut source)
        if _coconut_case_match_to_1 == "!":  #225 (line in Coconut source)
            _coconut_case_match_check_1 = True  #225 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #225 (line in Coconut source)
            return _coconut_tail_call_of(_marked_at)(settings, text, i)  #226 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #227 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_begin.match(text, i), lambda found: (  #228 (line in Coconut source)
            TokenBeginElement(  #229 (line in Coconut source)
                _split_name(found[1]),  #230 (line in Coconut source)
                _attributes(settings, found[2], i),  #231 (line in Coconut source)
                bool(found[3]),  #232 (line in Coconut source)
                0)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_at)  #216 (line in Coconut source)


def _found(found: _coconut.typing.Optional[_re.Match[str]], make: _coconut.typing.Callable[[_re.Match[str]], Token]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #238 (line in Coconut source)
    return None if found is None else (make(found), found.end())  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #238 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _instruction_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #242 (line in Coconut source)
    declaration = _xml_declaration.match(text, i)  #243 (line in Coconut source)
    if declaration:  #244 (line in Coconut source)
        return (  #245 (line in Coconut source)
            TokenXMLDeclaration(_attributes(settings, declaration[1], i)),  #246 (line in Coconut source)
            declaration.end())  #247 (line in Coconut source)
    found = _instruction.match(text, i)  #249 (line in Coconut source)
# (<?xml ...?> with something else in it isn't an instruction either)
    return _coconut_tail_call_of(_found)(  #251 (line in Coconut source)
        found if found and found[1] != "xml" else None,  #252 (line in Coconut source)
        lambda found: TokenInstruction(Instruction(found[1], found[2])))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_instruction_at)  #242 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def _marked_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #257 (line in Coconut source)
    """The same, for one that starts with <!."""  #258 (line in Coconut source)
    if text.startswith("<!--", i):  #259 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_comment.match(text, i), lambda found: TokenComment(found[1]))  #260 (line in Coconut source)
    if text.startswith("<![CDATA[", i):  #261 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_cdata.match(text, i), lambda found: TokenCDATA(found[1]))  #262 (line in Coconut source)
    return _coconut_tail_call_of(_found)(_doctype.match(text, i), _coconut_partial(_doctype_token, settings))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marked_at)  #257 (line in Coconut source)


def _doctype_token(settings: ParseSettings, found: _re.Match[str]) -> Token:  #266 (line in Coconut source)
    name, public, public_id, public_uri, system, system_uri, subset = found.groups()  #267 (line in Coconut source)
    external: Maybe[ExternalID] = (  #268 (line in Coconut source)
        Just(PublicID(public_id[1:-1], public_uri[1:-1])) if public  #269 (line in Coconut source)
        else Just(SystemID(system_uri[1:-1])) if system  #270 (line in Coconut source)
        else nothing)  #271 (line in Coconut source)
    entities = (  #273 (line in Coconut source)
        [] if settings.psIgnoreInternalEntityDeclarations else _declared_entities(subset))  #274 (line in Coconut source)
    return TokenDoctype(name, external, entities)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doctype_token)  #266 (line in Coconut source)


def _token_at(settings: ParseSettings, text: str, i: int, at_end: bool) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #279 (line in Coconut source)
    """
    The token at i, and where it ends, or None if that depends on what comes
    next. Raises a _Malformed if there can't be one.
    """  #283 (line in Coconut source)
    if text[i] == "&":  #284 (line in Coconut source)
        if not at_end and _unfinished_reference.match(text, i):  #285 (line in Coconut source)
            return None  #286 (line in Coconut source)
        content, end = _reference_at(settings, text, i)  #287 (line in Coconut source)
        return (TokenContent(content), end)  #288 (line in Coconut source)
    if text[i] != "<":  #289 (line in Coconut source)
        found = _text.match(text, i)  #290 (line in Coconut source)
        if found is None or (found.end() == len(text) and not at_end):  #291 (line in Coconut source)
            return None  #292 (line in Coconut source)
        return (TokenContent(ContentText(_normal(found[0]))), found.end())  #293 (line in Coconut source)
    token = _tag_at(settings, text, i)  #294 (line in Coconut source)
# (the newline after some of them belongs to them)
    if token is None or (  #296 (line in Coconut source)
        token[1] == len(text)  #297 (line in Coconut source)
        and not at_end  #298 (line in Coconut source)
        and (isinstance)(token[0], (TokenXMLDeclaration, TokenDoctype))):  #299 (line in Coconut source)
        if at_end or (token is None and _cannot_end(text, i)):  #301 (line in Coconut source)
            raise _Malformed(_expected(text, i), i)  #302 (line in Coconut source)
        return None  #303 (line in Coconut source)
    return token  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token_at)  #279 (line in Coconut source)


def _cannot_end(text: str, i: int) -> bool:  #307 (line in Coconut source)
    """Whether a tag isn't one, whatever comes next."""  #308 (line in Coconut source)
    return text[i + 1:i + 2] not in ("", "!", "?") and not _unfinished_tag.match(text, i)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cannot_end)  #307 (line in Coconut source)


def _expected(text: str, i: int) -> str:  #312 (line in Coconut source)
    return ("close tag" if text.startswith("</", i)  #313 (line in Coconut source)
        else "instruction" if text.startswith("<?", i)  #314 (line in Coconut source)
        else "comment" if text.startswith("<!--", i)  #315 (line in Coconut source)
        else "CDATA" if text.startswith("<![", i)  #316 (line in Coconut source)
        else "DOCTYPE" if text.startswith("<!", i)  #317 (line in Coconut source)
        else "open tag")  #318 (line in Coconut source)


# Tokens from text. The state is the text that's left, and where it starts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #312 (line in Coconut source)


class _Unread(_coconut.typing.NamedTuple("_Unread", [("text", 'str'), ("position", 'Position')])):  #325 (line in Coconut source)
    __slots__ = ()  #325 (line in Coconut source)
    _coconut_is_data = True  #325 (line in Coconut source)
    __match_args__ = ('text', 'position')  #325 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #325 (line in Coconut source)
    def __eq__(self, other):  #325 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #325 (line in Coconut source)
    def __hash__(self):  #325 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #325 (line in Coconut source)
    if not TYPE_CHECKING:  #325 (line in Coconut source)
        text: str  #325 (line in Coconut source)
        position: Position  #325 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #325 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #325 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #325 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #325 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #325 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, position,) = _coconut.data_field_getters(2)  #325 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #325 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'position'))  #325 (line in Coconut source)
class _Failed(_coconut.typing.NamedTuple("_Failed", [("error", 'Exception')])):  #326 (line in Coconut source)
    __slots__ = ()  #326 (line in Coconut source)
    _coconut_is_data = True  #326 (line in Coconut source)
    __match_args__ = ('error',)  #326 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #326 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #326 (line in Coconut source)
    def __eq__(self, other):  #326 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #326 (line in Coconut source)
    def __hash__(self):  #326 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #326 (line in Coconut source)
    if not TYPE_CHECKING:  #326 (line in Coconut source)
        error: Exception  #326 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #326 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #326 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #326 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #326 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #326 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #326 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #326 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #326 (line in Coconut source)


_unread = _Unread("", Position(1, 1, 0))  #329 (line in Coconut source)


if TYPE_CHECKING:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def _tokenize(settings: ParseSettings, state: T.Any, chunk: _coconut.typing.Optional[str]) -> _Step:  #332 (line in Coconut source)
        """
    Reads tokens, each with where it is. When one's malformed, the ones before
    it still come out first, and then the next step raises.
    """  #332 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #332 (line in Coconut source)
            if _coconut.isinstance(state, _Failed) or _coconut.isinstance(state, _Unread):  #332 (line in Coconut source)
                pass  #332 (line in Coconut source)
            else:  #332 (line in Coconut source)
                _coconut.match_must_be_total(state)  #332 (line in Coconut source)
        if _coconut.isinstance(state, _Failed):  #338 (line in Coconut source)
            err = state.error  #338 (line in Coconut source)
            raise err  #339 (line in Coconut source)
        if _coconut.isinstance(state, _Unread):  #340 (line in Coconut source)
            text = state.text  #340 (line in Coconut source)
            position = state.position  #340 (line in Coconut source)
            return _tokens_from(settings, text + (chunk or ""), 0, position, chunk is None, ())  #341 (line in Coconut source)


        raise _coconut.NotImplementedError  #332 (line in Coconut source)
else:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('2 settings, state, chunk', {"settings": 'ParseSettings', "state": 'T.Any', "chunk": '_coconut.typing.Optional[str]', "return": '_Step'})  #332 (line in Coconut source)
    def _tokenize(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
        """
    Reads tokens, each with where it is. When one's malformed, the ones before
    it still come out first, and then the next step raises.
    """  #332 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #332 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
        if not _coconut_match_check_0:  #338 (line in Coconut source)
            if _coconut_match_args_len == 3:  #338 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _Failed):  #338 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _Failed and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, _Failed, '_Failed', 1)  #338 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #338 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_2[0]  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_0 = True  #338 (line in Coconut source)
            if _coconut_match_check_0:  #338 (line in Coconut source)
                err = _coconut_match_set_name_err  #338 (line in Coconut source)

                raise err  #339 (line in Coconut source)

        if not _coconut_match_check_0:  #340 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("settings" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("chunk" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #340 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #340 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("chunk")  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, _Unread):  #340 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Unread and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, _Unread, '_Unread', 2)  #340 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_4  #340 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #340 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[0]  #340 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_5[1]  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_0 = True  #340 (line in Coconut source)
            if _coconut_match_check_0:  #340 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #340 (line in Coconut source)
                text = _coconut_match_set_name_text  #340 (line in Coconut source)
                position = _coconut_match_set_name_position  #340 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #340 (line in Coconut source)

                return _coconut_tail_call_of(_tokens_from)(settings, text + (chunk or ""), 0, position, chunk is None, ())  #341 (line in Coconut source)



        if _coconut_match_check_0 is False:  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tokenize', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)




@_coconut_tco  #344 (line in Coconut source)
def _tokens_from(  #344 (line in Coconut source)
    settings: ParseSettings,  #345 (line in Coconut source)
    text: str,  #346 (line in Coconut source)
    i: int,  #347 (line in Coconut source)
    position: Position,  #348 (line in Coconut source)
    at_end: bool,  #349 (line in Coconut source)
    found: T.Any  #350 (line in Coconut source)
    ) -> _Step:  #351 (line in Coconut source)
    while True:  #344 (line in Coconut source)
        if i == len(text):  #352 (line in Coconut source)
            return (_Unread("", position), _in_order(found))  #353 (line in Coconut source)
        try:  #354 (line in Coconut source)
            token = _token_at(settings, text, i, at_end)  #355 (line in Coconut source)
        except _Malformed as err:  #356 (line in Coconut source)
            failure = ParseError([err.args[0],], "Failed reading", position)  #357 (line in Coconut source)
            return (_Failed(failure), _in_order(found))  #358 (line in Coconut source)
        if token is None:  #359 (line in Coconut source)
            return (_Unread(text[i:], position), _in_order(found))  #360 (line in Coconut source)
        end = position.after(text[i:token[1]])  #361 (line in Coconut source)
        try:  #362 (line in Coconut source)
            _coconut_tre_check_0 = _tokens_from is _coconut_recursive_func_0  #362 (line in Coconut source)
        except _coconut.NameError:  #362 (line in Coconut source)
            _coconut_tre_check_0 = False  #362 (line in Coconut source)
        if _coconut_tre_check_0:  #362 (line in Coconut source)
            (settings, text, i, position, at_end, found,) = (  #362 (line in Coconut source)
                settings,  #363 (line in Coconut source)
                text,  #364 (line in Coconut source)
                token[1],  #365 (line in Coconut source)
                end,  #366 (line in Coconut source)
                at_end,  #367 (line in Coconut source)
                ((PositionRange(position, end), token[0]), found),)  #368 (line in Coconut source)
            continue  #362 (line in Coconut source)
        else:  #362 (line in Coconut source)
            return _coconut_tail_call_of(_tokens_from)(  #362 (line in Coconut source)
                settings,  #363 (line in Coconut source)
                text,  #364 (line in Coconut source)
                token[1],  #365 (line in Coconut source)
                end,  #366 (line in Coconut source)
                at_end,  #367 (line in Coconut source)
                ((PositionRange(position, end), token[0]), found))  #368 (line in Coconut source)
        return None  #344 (line in Coconut source)


_coconut_recursive_func_0 = _tokens_from  #344 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens_from)  #344 (line in Coconut source)


def _in_order(linked: T.Any) -> T.List[T.Any]:  #372 (line in Coconut source)
    return list(  #372 (line in Coconut source)
        unfold(lambda cell: cell or None, linked)  #373 (line in Coconut source)
        )[::-1]  #374 (line in Coconut source)


# Events from tokens. The state is the entities that have been declared, and the namespaces of
# each element that's open, innermost first:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #372 (line in Coconut source)


class _Level(_coconut.typing.NamedTuple("_Level", [("default", 'Maybe[str]'), ("prefixes", 'T.Mapping[str, str]')])):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ('default', 'prefixes')  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        default: Maybe[str]  #381 (line in Coconut source)
        prefixes: T.Mapping[str, str]  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default, prefixes,) = _coconut.data_field_getters(2)  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('default', 'prefixes'))  #381 (line in Coconut source)


_top = _Level(nothing, {})  #384 (line in Coconut source)
_XML_NAMESPACE = "http://www.w3.org/XML/1998/namespace"  #385 (line in Coconut source)


def _is_xmlns(name: _TName) -> bool:  #388 (line in Coconut source)
    return name[0] == "xmlns" or name == ("", "xmlns")  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_xmlns)  #388 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _declare(level: _Level, attribute: _TAttribute) -> _Level:  #391 (line in Coconut source)
    (prefix, local), value = attribute  #392 (line in Coconut source)
    namespace = _flat(value)  #393 (line in Coconut source)
    if prefix:  #394 (line in Coconut source)
        return _coconut_tail_call_of(level._replace)(prefixes={**level.prefixes, local: namespace})  #395 (line in Coconut source)
    return _coconut_tail_call_of(level._replace)(default=Just(namespace) if namespace else nothing)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declare)  #391 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def _to_name(is_attribute: bool, level: _Level, name: _TName) -> Name:  #399 (line in Coconut source)
    prefix, local = name  #400 (line in Coconut source)
    if not prefix:  #401 (line in Coconut source)
        return _coconut_tail_call_of(_name)(  #402 (line in Coconut source)
            local,  #403 (line in Coconut source)
            None if is_attribute or not (isinstance)(level.default, Just) else level.default.x,  #404 (line in Coconut source)
            None)  #405 (line in Coconut source)
    return _coconut_tail_call_of(_name)(  #407 (line in Coconut source)
        local, _XML_NAMESPACE if prefix == "xml" else level.prefixes.get(prefix), prefix)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_name)  #399 (line in Coconut source)


@_lru_cache(1024)  #412 (line in Coconut source)
@_coconut_tco  #413 (line in Coconut source)
def _name(local: str, namespace: _coconut.typing.Optional[str], prefix: _coconut.typing.Optional[str]) -> Name:  #413 (line in Coconut source)
    """A document's names are mostly the same ones, so this saves memory."""  #414 (line in Coconut source)
    return _coconut_tail_call_of(Name)(  #415 (line in Coconut source)
        local,  #416 (line in Coconut source)
        nothing if namespace is None else Just(namespace),  #417 (line in Coconut source)
        nothing if prefix is None else Just(prefix))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #412 (line in Coconut source)


if TYPE_CHECKING:  #422 (line in Coconut source)
    def _token_to_events(settings: ParseSettings, entities: T.Any, levels: T.Any, token: Token) -> (_coconut.typing.Tuple[T.Any, T.Any, T.List[Event]]):  #422 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #422 (line in Coconut source)
            if _coconut.isinstance(token, TokenBeginElement) or _coconut.isinstance(token, TokenEndElement) or _coconut.isinstance(token, TokenDoctype) or _coconut.isinstance(token, TokenComment) or _coconut.isinstance(token, TokenCDATA) or _coconut.isinstance(token, TokenInstruction) or _coconut.isinstance(token, TokenXMLDeclaration):  #422 (line in Coconut source)
                pass  #422 (line in Coconut source)
            elif _coconut.isinstance(token, TokenContent):  #422 (line in Coconut source)
                _coconut.match_unhandled(token)  #422 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = token[0]  #422 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ContentText, 1)[0] or ContentText) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ContentEntity, 1)[0] or ContentEntity):  #422 (line in Coconut source)
                    pass  #422 (line in Coconut source)
                else:  #422 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #422 (line in Coconut source)
            else:  #422 (line in Coconut source)
                _coconut.match_must_be_total(token)  #422 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #457 (line in Coconut source)
        if _coconut.isinstance(token, TokenContent) and _coconut.isinstance(token.content, ContentText) and _coconut.bool():  #433 (line in Coconut source)
            _coconut_case_token_0 = token  #434 (line in Coconut source)
            return (entities, levels, [EventContent(_coconut_case_token_0.content),])  #434 (line in Coconut source)
        if _coconut.isinstance(token, TokenBeginElement):  #435 (line in Coconut source)
            _coconut_case_name_0 = token.name  #435 (line in Coconut source)
            attributes = token.attributes  #435 (line in Coconut source)
            closed = token.closed  #435 (line in Coconut source)
            _coconut_case_declared_0 = [attribute for attribute in attributes if _is_xmlns(attribute[0])]  #436 (line in Coconut source)
            _coconut_case_level_0 = reduce(_declare, _coconut_case_declared_0, levels[0] if levels else _top)  #437 (line in Coconut source)
            event_name = _to_name(False, _coconut_case_level_0, _coconut_case_name_0)  #438 (line in Coconut source)
            kept = attributes if settings.psRetainNamespaces or not _coconut_case_declared_0 else [  #439 (line in Coconut source)
                attribute for attribute in attributes if not _is_xmlns(attribute[0])]  #440 (line in Coconut source)
            begin = EventBeginElement(event_name, [(  #442 (line in Coconut source)
                    Name(f"xmlns:{key[1]}") if key[0] == "xmlns" else _to_name(  #444 (line in Coconut source)
                        True, _coconut_case_level_0, key),  #445 (line in Coconut source)
                    _resolved(settings, entities, value) if entities else value)  #447 (line in Coconut source)
                for key, value in kept])  #449 (line in Coconut source)
            if closed:  #451 (line in Coconut source)
                return (entities, levels, [begin, EventEndElement(event_name)])  #452 (line in Coconut source)
            return (entities, (_coconut_case_level_0, levels), [begin,])  #453 (line in Coconut source)
        if _coconut.isinstance(token, TokenEndElement):  #454 (line in Coconut source)
            _coconut_case_name_1 = token.name  #454 (line in Coconut source)
            _coconut_case_level_1, outer = levels or (_top, ())  #455 (line in Coconut source)
            return (entities, outer, [EventEndElement(_to_name(False, _coconut_case_level_1, _coconut_case_name_1)),])  #456 (line in Coconut source)
        if _coconut.isinstance(token, TokenContent) and _coconut.isinstance(token.content, ContentEntity) and _coconut.bool():  #457 (line in Coconut source)
            _coconut_case_token_1 = _coconut_sentinel  #457 (line in Coconut source)
            _coconut_case_name_2 = _coconut.fields_of(ContentEntity)(token.content)[0]  #457 (line in Coconut source)
            expanded = _expand(settings, entities, [_coconut_case_token_1,]) if _coconut_case_name_2 in entities else None  #458 (line in Coconut source)
            if expanded is None:  #459 (line in Coconut source)
                return (entities, levels, [EventContent(_coconut_case_token_1.content),])  #460 (line in Coconut source)
            inner_levels, events = _events_of(settings, levels, expanded)  #461 (line in Coconut source)
            return (entities, inner_levels, events)  #462 (line in Coconut source)
        if _coconut.isinstance(token, TokenDoctype):  #463 (line in Coconut source)
            _coconut_case_name_3 = token.name  #463 (line in Coconut source)
            external = token.external  #463 (line in Coconut source)
            _coconut_case_declared_1 = token.entities  #463 (line in Coconut source)
            return (  #464 (line in Coconut source)
                {**dict(reversed(_coconut_case_declared_1)), **entities},  #465 (line in Coconut source)
                levels,  #466 (line in Coconut source)
                [EventBeginDoctype(_coconut_case_name_3, external), EventEndDoctype()])  #467 (line in Coconut source)
        if _coconut.isinstance(token, TokenComment):  #469 (line in Coconut source)
            _coconut_case_text_0 = token.text  #470 (line in Coconut source)
            return (entities, levels, [EventComment(_coconut_case_text_0),])  #470 (line in Coconut source)
        if _coconut.isinstance(token, TokenCDATA):  #472 (line in Coconut source)
            _coconut_case_text_1 = token.text  #472 (line in Coconut source)
            return (entities, levels, [EventCDATA(_coconut_case_text_1),])  #472 (line in Coconut source)
        if _coconut.isinstance(token, TokenInstruction):  #473 (line in Coconut source)
            instruction = token.instruction  #473 (line in Coconut source)
            return (entities, levels, [EventInstruction(instruction),])  #474 (line in Coconut source)
        if _coconut.isinstance(token, TokenXMLDeclaration):  #476 (line in Coconut source)
            return (entities, levels, [])  #476 (line in Coconut source)


        raise _coconut.NotImplementedError  #422 (line in Coconut source)
else:  #422 (line in Coconut source)
    @_coconut_match_params('0 settings, entities, levels, token', {"settings": 'ParseSettings', "entities": 'T.Any', "levels": 'T.Any', "token": 'Token', "return": '(_coconut.typing.Tuple[T.Any, T.Any, T.List[Event]])'})  #422 (line in Coconut source)
    def _token_to_events(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #422 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #422 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #422 (line in Coconut source)
        if not _coconut_match_check_1:  #429 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #429 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("entities" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("levels" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("token" in _coconut_match_kwargs)):  #429 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entities")  #429 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("levels")  #429 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("token")  #429 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TokenContent):  #429 (line in Coconut source)
                    _coconut_match_set_name_entities = _coconut_match_temp_6  #429 (line in Coconut source)
                    _coconut_match_set_name_levels = _coconut_match_temp_7  #429 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_8  #429 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TokenContent and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, TokenContent, 'TokenContent', 1)  #429 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #429 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #429 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, ContentText):  #429 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #429 (line in Coconut source)
                                if not _coconut_match_kwargs:  #429 (line in Coconut source)
                                    _coconut_match_check_1 = True  #429 (line in Coconut source)
            if _coconut_match_check_1:  #429 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #429 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #429 (line in Coconut source)
                token = _coconut_match_set_name_token  #429 (line in Coconut source)

                return (entities, levels, [EventContent(token.content),])  #434 (line in Coconut source)

        if not _coconut_match_check_1:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #435 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #435 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #435 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #435 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #435 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3]  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, TokenBeginElement):  #435 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is TokenBeginElement and _coconut.len(_coconut_match_temp_12) == 4 else _coconut_match_data_fields(_coconut_match_temp_12, TokenBeginElement, 'TokenBeginElement', 4)  #435 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #435 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #435 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_13[1]  #435 (line in Coconut source)
                        _coconut_match_set_name_closed = _coconut_match_temp_13[2]  #435 (line in Coconut source)
                        if not _coconut_match_kwargs:  #435 (line in Coconut source)
                            _coconut_match_check_1 = True  #435 (line in Coconut source)
            if _coconut_match_check_1:  #435 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #435 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #435 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #435 (line in Coconut source)
                name = _coconut_match_set_name_name  #435 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #435 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #435 (line in Coconut source)

                declared = [attribute for attribute in attributes if _is_xmlns(attribute[0])]  #436 (line in Coconut source)
                level = reduce(_declare, declared, levels[0] if levels else _top)  #437 (line in Coconut source)
                event_name = _to_name(False, level, name)  #438 (line in Coconut source)
                kept = attributes if settings.psRetainNamespaces or not declared else [  #439 (line in Coconut source)
                    attribute for attribute in attributes if not _is_xmlns(attribute[0])]  #440 (line in Coconut source)
                begin = EventBeginElement(event_name, [(  #442 (line in Coconut source)
                        Name(f"xmlns:{key[1]}") if key[0] == "xmlns" else _to_name(  #444 (line in Coconut source)
                            True, level, key),  #445 (line in Coconut source)
                        _resolved(settings, entities, value) if entities else value)  #447 (line in Coconut source)
                    for key, value in kept])  #449 (line in Coconut source)
                if closed:  #451 (line in Coconut source)
                    return (entities, levels, [begin, EventEndElement(event_name)])  #452 (line in Coconut source)
                return (entities, (level, levels), [begin,])  #453 (line in Coconut source)

        if not _coconut_match_check_1:  #454 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #454 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #454 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #454 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #454 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3]  #454 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, TokenEndElement):  #454 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is TokenEndElement and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, TokenEndElement, 'TokenEndElement', 1)  #454 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #454 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #454 (line in Coconut source)
                        if not _coconut_match_kwargs:  #454 (line in Coconut source)
                            _coconut_match_check_1 = True  #454 (line in Coconut source)
            if _coconut_match_check_1:  #454 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #454 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #454 (line in Coconut source)
                name = _coconut_match_set_name_name  #454 (line in Coconut source)

                level, outer = levels or (_top, ())  #455 (line in Coconut source)
                return (entities, outer, [EventEndElement(_to_name(False, level, name)),])  #456 (line in Coconut source)

        if not _coconut_match_check_1:  #457 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #457 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("settings" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("entities" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("levels" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("token" in _coconut_match_kwargs)):  #457 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("settings")  #457 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entities")  #457 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("levels")  #457 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("token")  #457 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, TokenContent):  #457 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_temp_16  #457 (line in Coconut source)
                    _coconut_match_set_name_entities = _coconut_match_temp_17  #457 (line in Coconut source)
                    _coconut_match_set_name_levels = _coconut_match_temp_18  #457 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_19  #457 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is TokenContent and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, TokenContent, 'TokenContent', 1)  #457 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #457 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20[0]  #457 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_21, ContentEntity):  #457 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #457 (line in Coconut source)
                            if _coconut_match_temp_22 is not None:  #457 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_22[0]  #457 (line in Coconut source)
                                if not _coconut_match_kwargs:  #457 (line in Coconut source)
                                    _coconut_match_check_1 = True  #457 (line in Coconut source)
            if _coconut_match_check_1:  #457 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #457 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #457 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #457 (line in Coconut source)
                token = _coconut_match_set_name_token  #457 (line in Coconut source)
                name = _coconut_match_set_name_name  #457 (line in Coconut source)

                expanded = _expand(settings, entities, [token,]) if name in entities else None  #458 (line in Coconut source)
                if expanded is None:  #459 (line in Coconut source)
                    return (entities, levels, [EventContent(token.content),])  #460 (line in Coconut source)
                inner_levels, events = _events_of(settings, levels, expanded)  #461 (line in Coconut source)
                return (entities, inner_levels, events)  #462 (line in Coconut source)

        if not _coconut_match_check_1:  #463 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #463 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #463 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #463 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #463 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3]  #463 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, TokenDoctype):  #463 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is TokenDoctype and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, TokenDoctype, 'TokenDoctype', 3)  #463 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #463 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #463 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_24[1]  #463 (line in Coconut source)
                        _coconut_match_set_name_declared = _coconut_match_temp_24[2]  #463 (line in Coconut source)
                        if not _coconut_match_kwargs:  #463 (line in Coconut source)
                            _coconut_match_check_1 = True  #463 (line in Coconut source)
            if _coconut_match_check_1:  #463 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #463 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #463 (line in Coconut source)
                name = _coconut_match_set_name_name  #463 (line in Coconut source)
                external = _coconut_match_set_name_external  #463 (line in Coconut source)
                declared = _coconut_match_set_name_declared  #463 (line in Coconut source)

                return ({**dict(reversed(declared)), **entities},  #465 (line in Coconut source)
                    levels,  #466 (line in Coconut source)
                    [EventBeginDoctype(name, external), EventEndDoctype()])  #467 (line in Coconut source)

        if not _coconut_match_check_1:  #469 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #469 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #469 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #469 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #469 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3]  #469 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, TokenComment):  #469 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is TokenComment and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, TokenComment, 'TokenComment', 1)  #469 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #469 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_26[0]  #469 (line in Coconut source)
                        if not _coconut_match_kwargs:  #469 (line in Coconut source)
                            _coconut_match_check_1 = True  #469 (line in Coconut source)
            if _coconut_match_check_1:  #469 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #469 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #469 (line in Coconut source)
                text = _coconut_match_set_name_text  #469 (line in Coconut source)

                return (entities, levels, [EventComment(text),])  #470 (line in Coconut source)

        if not _coconut_match_check_1:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #472 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #472 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #472 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #472 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3]  #472 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, TokenCDATA):  #472 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is TokenCDATA and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, TokenCDATA, 'TokenCDATA', 1)  #472 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #472 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_28[0]  #472 (line in Coconut source)
                        if not _coconut_match_kwargs:  #472 (line in Coconut source)
                            _coconut_match_check_1 = True  #472 (line in Coconut source)
            if _coconut_match_check_1:  #472 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #472 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #472 (line in Coconut source)
                text = _coconut_match_set_name_text  #472 (line in Coconut source)

                return (entities, levels, [EventCDATA(text),])  #472 (line in Coconut source)

        if not _coconut_match_check_1:  #473 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #473 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #473 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #473 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #473 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3]  #473 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, TokenInstruction):  #473 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is TokenInstruction and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, TokenInstruction, 'TokenInstruction', 1)  #473 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #473 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_30[0]  #473 (line in Coconut source)
                        if not _coconut_match_kwargs:  #473 (line in Coconut source)
                            _coconut_match_check_1 = True  #473 (line in Coconut source)
            if _coconut_match_check_1:  #473 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #473 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #473 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #473 (line in Coconut source)

                return (entities, levels, [EventInstruction(instruction),])  #474 (line in Coconut source)

        if not _coconut_match_check_1:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #476 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #476 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #476 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #476 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3]  #476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, TokenXMLDeclaration):  #476 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is TokenXMLDeclaration and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, TokenXMLDeclaration, 'TokenXMLDeclaration', 1)  #476 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #476 (line in Coconut source)
                        if not _coconut_match_kwargs:  #476 (line in Coconut source)
                            _coconut_match_check_1 = True  #476 (line in Coconut source)
            if _coconut_match_check_1:  #476 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #476 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #476 (line in Coconut source)

                return (entities, levels, [])  #476 (line in Coconut source)



        if _coconut_match_check_1 is False:  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_to_events', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)




def _events_of(  #479 (line in Coconut source)
    settings: ParseSettings,  #480 (line in Coconut source)
    levels: T.Any,  #481 (line in Coconut source)
    tokens: _coconut.typing.Iterable[Token]) -> (  #482 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.List[Event]]):  #483 (line in Coconut source)
    """The events of what an entity stands for."""  #484 (line in Coconut source)
    states = list(  #485 (line in Coconut source)
        scan(  #486 (line in Coconut source)
            lambda at, token: _token_to_events(settings, {}, at[1], token),  #487 (line in Coconut source)
            tokens,  #488 (line in Coconut source)
            ({}, levels, [])))  #489 (line in Coconut source)
    return (states[-1][1], [event for _, _, events in states for event in events])  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_events_of)  #479 (line in Coconut source)


def _resolved(  #495 (line in Coconut source)
    settings: ParseSettings,  #496 (line in Coconut source)
    entities: T.Any,  #497 (line in Coconut source)
    value: T.List[Content]  #498 (line in Coconut source)
    ) -> T.List[Content]:  #499 (line in Coconut source)
    """An attribute's value, with what its entities stand for."""  #500 (line in Coconut source)
    return [  #501 (line in Coconut source)
        token.content  #502 (line in Coconut source)
        for content in value  #503 (line in Coconut source)
        for token in (lambda _coconut_x: ([  #504 (line in Coconut source)
            TokenContent(content),] if _coconut_x is None else _coconut_x))(  #505 (line in Coconut source)
        _expand(settings, entities, [TokenContent(content),])) if  #504 (line in Coconut source)
        (isinstance)(token, TokenContent)  #507 (line in Coconut source)
        ] if any(((isinstance)(content, ContentEntity) for content in value)) else value  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #495 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def _expand(  #511 (line in Coconut source)
    settings: ParseSettings,  #512 (line in Coconut source)
    entities: T.Any,  #513 (line in Coconut source)
    tokens: T.List[Token]) -> _coconut.typing.Optional[T.List[Token]]:  #514 (line in Coconut source)
    """
    What there is instead of the entities in some tokens, or None if one isn't
    known, isn't well formed, or comes to too much. Each entity that's
    replaced counts, so an entity that has itself in it does too.
    """  #520 (line in Coconut source)

    @_coconut_tco  #522 (line in Coconut source)
    def go(waiting: T.Any, size: int, found: T.Any) -> _coconut.typing.Optional[T.List[Token]]:  #522 (line in Coconut source)
        while True:  #522 (line in Coconut source)
            if size > settings.psEntityExpansionSizeLimit:  #523 (line in Coconut source)
                return None  #524 (line in Coconut source)
            if not waiting:  #525 (line in Coconut source)
                return _coconut_tail_call_of(_in_order)(found)  #526 (line in Coconut source)
            token, rest = waiting  #527 (line in Coconut source)
            if not (  #528 (line in Coconut source)
                (isinstance)(token, TokenContent) and (isinstance)(token.content, ContentEntity)):  #529 (line in Coconut source)
                try:  #531 (line in Coconut source)
                    _coconut_tre_check_0 = go is _coconut_recursive_func_1  #531 (line in Coconut source)
                except _coconut.NameError:  #531 (line in Coconut source)
                    _coconut_tre_check_0 = False  #531 (line in Coconut source)
                if _coconut_tre_check_0:  #531 (line in Coconut source)
                    (waiting, size, found,) = (rest, size + len(_render_token(token).encode()), (token, found),)  #531 (line in Coconut source)
                    continue  #531 (line in Coconut source)
                else:  #531 (line in Coconut source)
                    return _coconut_tail_call_of(go)(rest, size + len(_render_token(token).encode()), (token, found))  #531 (line in Coconut source)

            inside = _inside(settings, entities, token.content.name)  #532 (line in Coconut source)
            if inside is None:  #535 (line in Coconut source)
                return None  #533 (line in Coconut source)
            return _coconut_tail_call_of(go)(  #536 (line in Coconut source)
                    reduce(lambda linked, inner: (inner, linked), reversed(inside), rest),  #537 (line in Coconut source)
                    size + 1,  #538 (line in Coconut source)
                    found)  #539 (line in Coconut source)
            return None  #522 (line in Coconut source)

    _coconut_recursive_func_1 = go  #522 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut, "Token": lambda: Token})  #522 (line in Coconut source)


    return _coconut_tail_call_of(go)(reduce(lambda linked, token: (token, linked), reversed(tokens), ()), 0, ())  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #511 (line in Coconut source)


def _inside(settings: ParseSettings, entities: T.Any, name: str) -> _coconut.typing.Optional[T.List[Token]]:  #546 (line in Coconut source)
    if name not in entities:  #547 (line in Coconut source)
        return None  #548 (line in Coconut source)
    try:  #549 (line in Coconut source)
        return [  #550 (line in Coconut source)
            token  #551 (line in Coconut source)
            for _,  #552 (line in Coconut source)
            token in _transduce(_partial(_tokenize, settings), _unread, [entities[name],])]  #553 (line in Coconut source)
    except ParseError:  #555 (line in Coconut source)
        return None  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #546 (line in Coconut source)


_no_events = ({}, ())  #559 (line in Coconut source)


def _eventize(settings: ParseSettings, at: _Step, positioned: T.Any) -> _Step:  #562 (line in Coconut source)
    """Events with where they are, from a token with where it is."""  #563 (line in Coconut source)
    position, token = positioned  #564 (line in Coconut source)
    (entities_before, levels_before), _ = at  #565 (line in Coconut source)
    entities, levels, events = _token_to_events(  #566 (line in Coconut source)
        settings, entities_before, levels_before, token)  #567 (line in Coconut source)
    return ((entities, levels), [(Just(position), event) for event in events])  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eventize)  #562 (line in Coconut source)


_no_text = (_unread, _no_events)  #572 (line in Coconut source)


def _parse_step(settings: ParseSettings, state: T.Any, chunk: _coconut.typing.Optional[str]) -> _Step:  #575 (line in Coconut source)
    """Events with where they are, from text, but without the beginning and the end of the document."""  #576 (line in Coconut source)
    unread, at = state  #577 (line in Coconut source)
# (a byte order mark isn't part of the document)
    text = chunk.removeprefix("\ufeff") if chunk and unread == _unread else chunk  #579 (line in Coconut source)
    new_unread, tokens = _tokenize(settings, unread, text)  #580 (line in Coconut source)
    states = list(scan(_partial(_eventize, settings), tokens, (at, [])))  #581 (line in Coconut source)
    return ((new_unread, states[-1][0]), flatten(map(_coconut.operator.itemgetter((1)), states)))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_step)  #575 (line in Coconut source)


def _parse_events(settings: ParseSettings, text: str) -> _coconut.typing.Iterable[T.Any]:  #585 (line in Coconut source)
    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [(nothing, EventBeginDocument()),],  #587 (line in Coconut source)
        lambda: _transduce(  #588 (line in Coconut source)
            _partial(_parse_step, settings),  #589 (line in Coconut source)
            _no_text,  #590 (line in Coconut source)
            (text[i:i + 65536] for i in range(0, len(text), 65536))),  #591 (line in Coconut source)
        lambda: [(nothing, EventEndDocument()),]))))  #593 (line in Coconut source)


# The encoding of some bytes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_events)  #585 (line in Coconut source)


_marks = [  #600 (line in Coconut source)
    (b"\0\0\xfe\xff", "utf-32-be"),  #601 (line in Coconut source)
    (b"\xff\xfe\0\0", "utf-32-le"),  #602 (line in Coconut source)
    (b"\xfe\xff", "utf-16-be"),  #603 (line in Coconut source)
    (b"\xff\xfe", "utf-16-le"),  #604 (line in Coconut source)
    (b"\xef\xbb\xbf", "utf-8")]  #605 (line in Coconut source)
_unmarked = {  #607 (line in Coconut source)
    b"\0\0\0<": "utf-32-be",  #608 (line in Coconut source)
    b"<\0\0\0": "utf-32-le",  #609 (line in Coconut source)
    b"\0<\0?": "utf-16-be",  #610 (line in Coconut source)
    b"<\0?\0": "utf-16-le"}  #611 (line in Coconut source)
_declared_encoding = _re.compile(br"""<\?xml[^>]*?\sencoding\s*=\s*["']([\w.:-]+)["']""")  #613 (line in Coconut source)


def _encoding_of(start: bytes) -> (_coconut.typing.Tuple[str, int]):  #616 (line in Coconut source)
    """The name of an encoding, and how many bytes to skip, from how a document starts."""  #617 (line in Coconut source)
    marked = [(name, len(mark)) for mark, name in _marks if start.startswith(mark)]  #618 (line in Coconut source)
    declared = _declared_encoding.match(start)  #619 (line in Coconut source)
    return (  #620 (line in Coconut source)
        marked[0] if marked  #621 (line in Coconut source)
        else (_unmarked[start[:4]], 0) if start[:4] in _unmarked  #622 (line in Coconut source)
        else (_known_encoding(declared[1].decode("ascii", "replace")), 0) if declared  #623 (line in Coconut source)
        else ("utf-8", 0))  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoding_of)  #616 (line in Coconut source)


def _known_encoding(name: str) -> str:  #628 (line in Coconut source)
    try:  #629 (line in Coconut source)
# (bytes that say in ASCII that they're UTF-16 can't be)
        return name if "<".encode(name) == b"<" else "utf-8"  #631 (line in Coconut source)
    except (LookupError, UnicodeError):  #632 (line in Coconut source)
        return "utf-8"  #633 (line in Coconut source)


# Settings for writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known_encoding)  #628 (line in Coconut source)


if TYPE_CHECKING:  #639 (line in Coconut source)
    _AttrOrder = _coconut.TypeAliasType("_AttrOrder", '_coconut.typing.Callable[[Name, T.Mapping[Name, str]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Name, str])]]')  # type: _coconut.typing.TypeAlias  #639 (line in Coconut source)
else:  #639 (line in Coconut source)
    _AttrOrder = _coconut_type_alias('_AttrOrder', '_coconut.typing.Callable[[Name, T.Mapping[Name, str]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Name, str])]]', _coconut.globals())  #639 (line in Coconut source)



def _in_name_order(  #642 (line in Coconut source)
    _: Name,  #643 (line in Coconut source)
    attributes: T.Mapping[Name, str]  #644 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[Name, str])]:  #645 (line in Coconut source)
    return sorted(attributes.items(), key=_coconut.operator.itemgetter((0)))  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_name_order)  #642 (line in Coconut source)


class RenderSettings(_coconut.typing.NamedTuple("RenderSettings", [("rsPretty", 'bool'), ("rsNamespaces", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("rsAttrOrder", '_AttrOrder'), ("rsUseCDATA", '_coconut.typing.Callable[[Content], bool]'), ("rsXMLDeclaration", 'bool')])):  #648 (line in Coconut source)
    """
    data RenderSettings = RenderSettings {rsPretty :: Bool, rsNamespaces :: [(Text, Text)], rsAttrOrder :: Name -> Map Name Text -> [(Name, Text)], rsUseCDATA :: Content -> Bool, rsXMLDeclaration :: Bool}
    -- whether to put elements on lines of their own; prefixes and what
    --  namespaces they're for, to declare at the start; what order the
    --  attributes of a Text.XML element go in; what text to write as CDATA;
    --  and whether to start with <?xml ...?>
    """  #661 (line in Coconut source)


# Text from tokens:


# (written as they are, a \r would be read as a newline, and in an attribute, all of these as spaces)
    __slots__ = ()  #648 (line in Coconut source)
    _coconut_is_data = True  #648 (line in Coconut source)
    __match_args__ = ('rsPretty', 'rsNamespaces', 'rsAttrOrder', 'rsUseCDATA', 'rsXMLDeclaration')  #648 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #648 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #648 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #648 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #648 (line in Coconut source)
    def __eq__(self, other):  #648 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #648 (line in Coconut source)
    def __hash__(self):  #648 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #648 (line in Coconut source)
    if not TYPE_CHECKING:  #648 (line in Coconut source)
        rsPretty: bool  #648 (line in Coconut source)
        rsNamespaces: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #648 (line in Coconut source)
        rsAttrOrder: _AttrOrder  #648 (line in Coconut source)
        rsUseCDATA: _coconut.typing.Callable[[Content], bool]  #648 (line in Coconut source)
        rsXMLDeclaration: bool  #648 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #648 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #648 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #648 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #648 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #648 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rsPretty, rsNamespaces, rsAttrOrder, rsUseCDATA, rsXMLDeclaration,) = _coconut.data_field_getters(5)  #648 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #648 (line in Coconut source)
    def __new__(cls,  #648 (line in Coconut source)
        rsPretty: bool=False,  #649 (line in Coconut source)
        rsNamespaces: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=(),  #650 (line in Coconut source)
        rsAttrOrder: _AttrOrder=_in_name_order,  #651 (line in Coconut source)
        rsUseCDATA: _coconut.typing.Callable[[Content], bool]=const(False),  #652 (line in Coconut source)
        rsXMLDeclaration: bool=True):  #653 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rsPretty, rsNamespaces, rsAttrOrder, rsUseCDATA, rsXMLDeclaration))  #648 (line in Coconut source)
    if not TYPE_CHECKING:  #648 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #648 (line in Coconut source)
        _field_defaults = {"rsPretty": __new__.__defaults__[0], "rsNamespaces": __new__.__defaults__[1], "rsAttrOrder": __new__.__defaults__[2], "rsUseCDATA": __new__.__defaults__[3], "rsXMLDeclaration": __new__.__defaults__[4]}  #648 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rsPretty', 'rsNamespaces', 'rsAttrOrder', 'rsUseCDATA', 'rsXMLDeclaration'))  #648 (line in Coconut source)

_text_escapes = str.maketrans({"<": "&lt;", ">": "&gt;", "&": "&amp;", "\r": "&#13;"})  #668 (line in Coconut source)
_attribute_escapes = str.maketrans({  #669 (line in Coconut source)
        "<": "&lt;",  #671 (line in Coconut source)
        "&": "&amp;",  #672 (line in Coconut source)
        '"': "&quot;",  #673 (line in Coconut source)
        "\t": "&#9;",  #674 (line in Coconut source)
        "\n": "&#10;",  #675 (line in Coconut source)
        "\r": "&#13;"})  #676 (line in Coconut source)


def _render_name(name: _TName) -> str:  #681 (line in Coconut source)
    return f"{name[0]}:{name[1]}" if name[0] else name[1]  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_name)  #681 (line in Coconut source)


def _render_attributes(before: str, attributes: _coconut.typing.Iterable[_TAttribute]) -> str:  #684 (line in Coconut source)
    return "".join(  #684 (line in Coconut source)
        (f'{before}{_render_name(name)}="{"".join((_render_content(_attribute_escapes, content) for content in value))}"'  #685 (line in Coconut source)
        for name, value in attributes))  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_attributes)  #684 (line in Coconut source)


if TYPE_CHECKING:  #690 (line in Coconut source)
    @_coconut_tco  #690 (line in Coconut source)
    def _render_content(escapes: T.Any, content: Content) -> str:  #690 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #690 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(ContentText, 1)[0] or ContentText) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentEntity, 1)[0] or ContentEntity):  #690 (line in Coconut source)
                pass  #690 (line in Coconut source)
            else:  #690 (line in Coconut source)
                _coconut.match_must_be_total(content)  #690 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #692 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #693 (line in Coconut source)
        if _coconut.isinstance(content, ContentText):  #692 (line in Coconut source)
            text = _coconut.fields_of(ContentText)(content)[0]  #692 (line in Coconut source)
            return text.translate(escapes)  #692 (line in Coconut source)
        if _coconut.isinstance(content, ContentEntity):  #693 (line in Coconut source)
            name = _coconut.fields_of(ContentEntity)(content)[0]  #693 (line in Coconut source)
            return f"&{name};"  #693 (line in Coconut source)


        raise _coconut.NotImplementedError  #690 (line in Coconut source)
else:  #690 (line in Coconut source)
    @_coconut_tco  #690 (line in Coconut source)
    @_coconut_match_params('2 escapes, content', {"escapes": 'T.Any', "content": 'Content', "return": 'str'})  #690 (line in Coconut source)
    def _render_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #690 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #690 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #690 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #690 (line in Coconut source)
        if not _coconut_match_check_2:  #692 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("escapes" not in _coconut_match_kwargs):  #692 (line in Coconut source)
                _coconut_match_set_name_escapes = _coconut_match_args[0]  #692 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #692 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, ContentText):  #692 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #692 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #692 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_34[0]  #692 (line in Coconut source)
                        if not _coconut_match_kwargs:  #692 (line in Coconut source)
                            _coconut_match_check_2 = True  #692 (line in Coconut source)
            if _coconut_match_check_2:  #692 (line in Coconut source)
                escapes = _coconut_match_set_name_escapes  #692 (line in Coconut source)
                text = _coconut_match_set_name_text  #692 (line in Coconut source)

                return _coconut_tail_call_of(text.translate)(escapes)  #692 (line in Coconut source)

        if not _coconut_match_check_2:  #693 (line in Coconut source)
            if _coconut_match_args_len == 2:  #693 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #693 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, ContentEntity):  #693 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #693 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #693 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_36[0]  #693 (line in Coconut source)
                        if not _coconut_match_kwargs:  #693 (line in Coconut source)
                            _coconut_match_check_2 = True  #693 (line in Coconut source)
            if _coconut_match_check_2:  #693 (line in Coconut source)
                name = _coconut_match_set_name_name  #693 (line in Coconut source)

                return f"&{name};"  #693 (line in Coconut source)



        if _coconut_match_check_2 is False:  #690 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_content', _coconut_match_args, _coconut_match_kwargs)  #690 (line in Coconut source)




if TYPE_CHECKING:  #696 (line in Coconut source)
    @_coconut_tco  #696 (line in Coconut source)
    def _render_token(token: Token) -> str:  #696 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #696 (line in Coconut source)
            if _coconut.isinstance(token, TokenContent) or _coconut.isinstance(token, TokenBeginElement) or _coconut.isinstance(token, TokenEndElement) or _coconut.isinstance(token, TokenCDATA) or _coconut.isinstance(token, TokenComment) or _coconut.isinstance(token, TokenDoctype) or _coconut.isinstance(token, TokenXMLDeclaration):  #696 (line in Coconut source)
                pass  #696 (line in Coconut source)
            elif _coconut.isinstance(token, TokenInstruction):  #696 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = token[0]  #696 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Instruction, 2)[0] or Instruction):  #696 (line in Coconut source)
                    pass  #696 (line in Coconut source)
                else:  #696 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #696 (line in Coconut source)
            else:  #696 (line in Coconut source)
                _coconut.match_must_be_total(token)  #696 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Instruction, 'Instruction', 2)  # type: _coconut_matched_fields  #709 (line in Coconut source)
        if _coconut.isinstance(token, TokenContent):  #698 (line in Coconut source)
            content = token.content  #698 (line in Coconut source)
            return _render_content(_text_escapes, content)  #698 (line in Coconut source)
        if _coconut.isinstance(token, TokenBeginElement):  #699 (line in Coconut source)
            _coconut_case_name_4 = token.name  #699 (line in Coconut source)
            _coconut_case_attributes_0 = token.attributes  #699 (line in Coconut source)
            closed = token.closed  #699 (line in Coconut source)
            indent = token.indent  #699 (line in Coconut source)
# (the first of the attributes with the same name)
            _coconut_where_unique_0 = list({key: (key, value) for key, value in reversed(_coconut_case_attributes_0)}.values())[::-1] if len(  #702 (line in Coconut source)
                {key for key, _ in _coconut_case_attributes_0}  #703 (line in Coconut source)
                ) < len(_coconut_case_attributes_0) else _coconut_case_attributes_0  #704 (line in Coconut source)
            _coconut_where_before_0 = " " if indent == 0 or len(_coconut_where_unique_0) < 3 else "\n" + " " * indent  #705 (line in Coconut source)
            return f"<{_render_name(_coconut_case_name_4)}{_render_attributes(_coconut_where_before_0, _coconut_where_unique_0)}{'/>' if closed else '>'}"  #700 (line in Coconut source)

        if _coconut.isinstance(token, TokenEndElement):  #706 (line in Coconut source)
            _coconut_case_name_5 = token.name  #706 (line in Coconut source)
            return f"</{_render_name(_coconut_case_name_5)}>"  #706 (line in Coconut source)
        if _coconut.isinstance(token, TokenCDATA):  #707 (line in Coconut source)
            _coconut_case_text_2 = token.text  #707 (line in Coconut source)
            return f"<![CDATA[{_coconut_case_text_2.replace(']]>', ']]]]><![CDATA[>')}]]>"  #707 (line in Coconut source)
        if _coconut.isinstance(token, TokenComment):  #708 (line in Coconut source)
            _coconut_case_text_3 = token.text  #708 (line in Coconut source)
            return f"<!--{_coconut_case_text_3}-->"  #708 (line in Coconut source)
        if _coconut.isinstance(token, TokenInstruction) and _coconut.isinstance(token.instruction, Instruction) and _coconut.bool():  #709 (line in Coconut source)
            target = _coconut.fields_of(Instruction)(token.instruction)[0]  #709 (line in Coconut source)
            _coconut_case_text_4 = _coconut.fields_of(Instruction)(token.instruction)[1]  #709 (line in Coconut source)
            return f"<?{target} {_coconut_case_text_4}?>"  #709 (line in Coconut source)
        if _coconut.isinstance(token, TokenDoctype):  #710 (line in Coconut source)
            _coconut_case_name_6 = token.name  #710 (line in Coconut source)
            external = token.external  #710 (line in Coconut source)
            return (f"<!DOCTYPE {_coconut_case_name_6}{maybe('', _render_external, external)}>")  #711 (line in Coconut source)
        if _coconut.isinstance(token, TokenXMLDeclaration):  #713 (line in Coconut source)
            _coconut_case_attributes_1 = token.attributes  #713 (line in Coconut source)
            return (f"<?xml{_render_attributes(' ', _coconut_case_attributes_1)}?>")  #714 (line in Coconut source)


        raise _coconut.NotImplementedError  #696 (line in Coconut source)
else:  #696 (line in Coconut source)
    @_coconut_tco  #696 (line in Coconut source)
    @_coconut_match_params('1 token', {"token": 'Token', "return": 'str'})  #696 (line in Coconut source)
    def _render_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #696 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #696 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #696 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #696 (line in Coconut source)
        if not _coconut_match_check_3:  #698 (line in Coconut source)
            if _coconut_match_args_len == 1:  #698 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #698 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, TokenContent):  #698 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is TokenContent and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, TokenContent, 'TokenContent', 1)  #698 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #698 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_38[0]  #698 (line in Coconut source)
                        if not _coconut_match_kwargs:  #698 (line in Coconut source)
                            _coconut_match_check_3 = True  #698 (line in Coconut source)
            if _coconut_match_check_3:  #698 (line in Coconut source)
                content = _coconut_match_set_name_content  #698 (line in Coconut source)

                return _coconut_tail_call_of(_render_content)(_text_escapes, content)  #698 (line in Coconut source)

        if not _coconut_match_check_3:  #699 (line in Coconut source)
            if _coconut_match_args_len == 1:  #699 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #699 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, TokenBeginElement):  #699 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is TokenBeginElement and _coconut.len(_coconut_match_temp_39) == 4 else _coconut_match_data_fields(_coconut_match_temp_39, TokenBeginElement, 'TokenBeginElement', 4)  #699 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #699 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_40[0]  #699 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_40[1]  #699 (line in Coconut source)
                        _coconut_match_set_name_closed = _coconut_match_temp_40[2]  #699 (line in Coconut source)
                        _coconut_match_set_name_indent = _coconut_match_temp_40[3]  #699 (line in Coconut source)
                        if not _coconut_match_kwargs:  #699 (line in Coconut source)
                            _coconut_match_check_3 = True  #699 (line in Coconut source)
            if _coconut_match_check_3:  #699 (line in Coconut source)
                name = _coconut_match_set_name_name  #699 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #699 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #699 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #699 (line in Coconut source)


                _coconut_where_unique_0 = list({key: (key, value) for key, value in reversed(attributes)}.values())[::-1] if len(  #702 (line in Coconut source)
                    {key for key, _ in attributes}  #703 (line in Coconut source)
                    ) < len(attributes) else attributes  #704 (line in Coconut source)
                _coconut_where_before_0 = " " if indent == 0 or len(_coconut_where_unique_0) < 3 else "\n" + " " * indent  #705 (line in Coconut source)
                return f"<{_render_name(name)}{_render_attributes(_coconut_where_before_0, _coconut_where_unique_0)}{'/>' if closed else '>'}"  #700 (line in Coconut source)


        if not _coconut_match_check_3:  #706 (line in Coconut source)
            if _coconut_match_args_len == 1:  #706 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #706 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, TokenEndElement):  #706 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is TokenEndElement and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, TokenEndElement, 'TokenEndElement', 1)  #706 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #706 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_42[0]  #706 (line in Coconut source)
                        if not _coconut_match_kwargs:  #706 (line in Coconut source)
                            _coconut_match_check_3 = True  #706 (line in Coconut source)
            if _coconut_match_check_3:  #706 (line in Coconut source)
                name = _coconut_match_set_name_name  #706 (line in Coconut source)

                return f"</{_render_name(name)}>"  #706 (line in Coconut source)

        if not _coconut_match_check_3:  #707 (line in Coconut source)
            if _coconut_match_args_len == 1:  #707 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #707 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, TokenCDATA):  #707 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is TokenCDATA and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, TokenCDATA, 'TokenCDATA', 1)  #707 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #707 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_44[0]  #707 (line in Coconut source)
                        if not _coconut_match_kwargs:  #707 (line in Coconut source)
                            _coconut_match_check_3 = True  #707 (line in Coconut source)
            if _coconut_match_check_3:  #707 (line in Coconut source)
                text = _coconut_match_set_name_text  #707 (line in Coconut source)

                return f"<![CDATA[{text.replace(']]>', ']]]]><![CDATA[>')}]]>"  #707 (line in Coconut source)

        if not _coconut_match_check_3:  #708 (line in Coconut source)
            if _coconut_match_args_len == 1:  #708 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #708 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, TokenComment):  #708 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is TokenComment and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, TokenComment, 'TokenComment', 1)  #708 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #708 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_46[0]  #708 (line in Coconut source)
                        if not _coconut_match_kwargs:  #708 (line in Coconut source)
                            _coconut_match_check_3 = True  #708 (line in Coconut source)
            if _coconut_match_check_3:  #708 (line in Coconut source)
                text = _coconut_match_set_name_text  #708 (line in Coconut source)

                return f"<!--{text}-->"  #708 (line in Coconut source)

        if not _coconut_match_check_3:  #709 (line in Coconut source)
            if _coconut_match_args_len == 1:  #709 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #709 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, TokenInstruction):  #709 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is TokenInstruction and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, TokenInstruction, 'TokenInstruction', 1)  #709 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #709 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[0]  #709 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, Instruction):  #709 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Instruction, 'Instruction', 2)  # type: _coconut_matched_fields  #709 (line in Coconut source)
                            if _coconut_match_temp_50 is not None:  #709 (line in Coconut source)
                                _coconut_match_set_name_target = _coconut_match_temp_50[0]  #709 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_50[1]  #709 (line in Coconut source)
                                if not _coconut_match_kwargs:  #709 (line in Coconut source)
                                    _coconut_match_check_3 = True  #709 (line in Coconut source)
            if _coconut_match_check_3:  #709 (line in Coconut source)
                target = _coconut_match_set_name_target  #709 (line in Coconut source)
                text = _coconut_match_set_name_text  #709 (line in Coconut source)

                return f"<?{target} {text}?>"  #709 (line in Coconut source)

        if not _coconut_match_check_3:  #710 (line in Coconut source)
            if _coconut_match_args_len == 1:  #710 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #710 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, TokenDoctype):  #710 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is TokenDoctype and _coconut.len(_coconut_match_temp_51) == 3 else _coconut_match_data_fields(_coconut_match_temp_51, TokenDoctype, 'TokenDoctype', 3)  #710 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #710 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_52[0]  #710 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_52[1]  #710 (line in Coconut source)
                        if not _coconut_match_kwargs:  #710 (line in Coconut source)
                            _coconut_match_check_3 = True  #710 (line in Coconut source)
            if _coconut_match_check_3:  #710 (line in Coconut source)
                name = _coconut_match_set_name_name  #710 (line in Coconut source)
                external = _coconut_match_set_name_external  #710 (line in Coconut source)

                return (f"<!DOCTYPE {name}{maybe('', _render_external, external)}>")  #711 (line in Coconut source)

        if not _coconut_match_check_3:  #713 (line in Coconut source)
            if _coconut_match_args_len == 1:  #713 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #713 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, TokenXMLDeclaration):  #713 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is TokenXMLDeclaration and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, TokenXMLDeclaration, 'TokenXMLDeclaration', 1)  #713 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #713 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_54[0]  #713 (line in Coconut source)
                        if not _coconut_match_kwargs:  #713 (line in Coconut source)
                            _coconut_match_check_3 = True  #713 (line in Coconut source)
            if _coconut_match_check_3:  #713 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #713 (line in Coconut source)

                return (f"<?xml{_render_attributes(' ', attributes)}?>")  #714 (line in Coconut source)



        if _coconut_match_check_3 is False:  #696 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_token', _coconut_match_args, _coconut_match_kwargs)  #696 (line in Coconut source)




if TYPE_CHECKING:  #718 (line in Coconut source)
    def _render_external(external: ExternalID) -> str:  #718 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #718 (line in Coconut source)
            if _coconut.isinstance(external, _coconut.unhandled_data_type(SystemID, 1)[0] or SystemID) or _coconut.isinstance(external, _coconut.unhandled_data_type(PublicID, 2)[0] or PublicID):  #718 (line in Coconut source)
                pass  #718 (line in Coconut source)
            else:  #718 (line in Coconut source)
                _coconut.match_must_be_total(external)  #718 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, SystemID, 'SystemID', 1)  # type: _coconut_matched_fields  #720 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, PublicID, 'PublicID', 2)  # type: _coconut_matched_fields  #721 (line in Coconut source)
        if _coconut.isinstance(external, SystemID):  #720 (line in Coconut source)
            _coconut_case_uri_0 = _coconut.fields_of(SystemID)(external)[0]  #720 (line in Coconut source)
            return f' SYSTEM "{_coconut_case_uri_0}"'  #720 (line in Coconut source)
        if _coconut.isinstance(external, PublicID):  #721 (line in Coconut source)
            public = _coconut.fields_of(PublicID)(external)[0]  #721 (line in Coconut source)
            _coconut_case_uri_1 = _coconut.fields_of(PublicID)(external)[1]  #721 (line in Coconut source)
            return f' PUBLIC "{public}" "{_coconut_case_uri_1}"'  #721 (line in Coconut source)


# Tokens from events. The state is the namespaces of the elements that are open, how many there
# are, and an element that's about to begin, because if it ends right away it's written <a/>:


        raise _coconut.NotImplementedError  #718 (line in Coconut source)
else:  #718 (line in Coconut source)
    @_coconut_match_params('1 external', {"external": 'ExternalID', "return": 'str'})  #718 (line in Coconut source)
    def _render_external(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #718 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #718 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #718 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #718 (line in Coconut source)
        if not _coconut_match_check_4:  #720 (line in Coconut source)
            if _coconut_match_args_len == 1:  #720 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #720 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, SystemID):  #720 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, SystemID, 'SystemID', 1)  # type: _coconut_matched_fields  #720 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #720 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_56[0]  #720 (line in Coconut source)
                        if not _coconut_match_kwargs:  #720 (line in Coconut source)
                            _coconut_match_check_4 = True  #720 (line in Coconut source)
            if _coconut_match_check_4:  #720 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #720 (line in Coconut source)

                return f' SYSTEM "{uri}"'  #720 (line in Coconut source)

        if not _coconut_match_check_4:  #721 (line in Coconut source)
            if _coconut_match_args_len == 1:  #721 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #721 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, PublicID):  #721 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, PublicID, 'PublicID', 2)  # type: _coconut_matched_fields  #721 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #721 (line in Coconut source)
                        _coconut_match_set_name_public = _coconut_match_temp_58[0]  #721 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_58[1]  #721 (line in Coconut source)
                        if not _coconut_match_kwargs:  #721 (line in Coconut source)
                            _coconut_match_check_4 = True  #721 (line in Coconut source)
            if _coconut_match_check_4:  #721 (line in Coconut source)
                public = _coconut_match_set_name_public  #721 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #721 (line in Coconut source)

                return f' PUBLIC "{public}" "{uri}"'  #721 (line in Coconut source)







        if _coconut_match_check_4 is False:  #718 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_external', _coconut_match_args, _coconut_match_kwargs)  #718 (line in Coconut source)




class _Writing(_coconut.typing.NamedTuple("_Writing", [("levels", 'T.Any'), ("depth", 'int'), ("beginning", '_coconut.typing.Optional[EventBeginElement]')])):  #728 (line in Coconut source)
    __slots__ = ()  #728 (line in Coconut source)
    _coconut_is_data = True  #728 (line in Coconut source)
    __match_args__ = ('levels', 'depth', 'beginning')  #728 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #728 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #728 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #728 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #728 (line in Coconut source)
    def __eq__(self, other):  #728 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #728 (line in Coconut source)
    def __hash__(self):  #728 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #728 (line in Coconut source)
    if not TYPE_CHECKING:  #728 (line in Coconut source)
        levels: T.Any  #728 (line in Coconut source)
        depth: int  #728 (line in Coconut source)
        beginning: _coconut.typing.Optional[EventBeginElement]  #728 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #728 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #728 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #728 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #728 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #728 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (levels, depth, beginning,) = _coconut.data_field_getters(3)  #728 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #728 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('levels', 'depth', 'beginning'))  #728 (line in Coconut source)


_no_writing = _Writing((), 0, None)  #731 (line in Coconut source)
_xml_declaration_token = TokenXMLDeclaration([  #732 (line in Coconut source)
    (("", "version"), [ContentText("1.0"),]),  #733 (line in Coconut source)
    (("", "encoding"), [ContentText("UTF-8"),])])  #734 (line in Coconut source)


@_coconut_tco  #738 (line in Coconut source)
def _render_event(  #738 (line in Coconut source)
    settings: RenderSettings,  #739 (line in Coconut source)
    state: _Writing,  #740 (line in Coconut source)
    event: _coconut.typing.Optional[Event]) -> (  #741 (line in Coconut source)
    _coconut.typing.Tuple[_Writing, T.List[str]]):  #742 (line in Coconut source)
    if state.beginning is None:  #743 (line in Coconut source)
        return _coconut_tail_call_of(_render_next)(settings, state, event)  #744 (line in Coconut source)
    closed = (isinstance)(event, EventEndElement) and event.name == state.beginning.name  #745 (line in Coconut source)
    token, level = _begin_token(settings, state, state.beginning, closed)  #746 (line in Coconut source)
    written = _render_token(token)  #747 (line in Coconut source)
    if closed:  #748 (line in Coconut source)
        return (state._replace(beginning=None), [written,])  #749 (line in Coconut source)
    new_state, following = _render_next(  #750 (line in Coconut source)
        settings, _Writing((level, state.levels), state.depth + 1, None), event)  #751 (line in Coconut source)
    return (new_state, [written, *following])  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_event)  #738 (line in Coconut source)


if TYPE_CHECKING:  #756 (line in Coconut source)
    def _render_next(settings: RenderSettings, state: _Writing, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Writing, T.List[str]]):  #756 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #762 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #767 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #773 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #779 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #780 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #781 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, EventBeginDoctype, 'EventBeginDoctype', 2)  # type: _coconut_matched_fields  #784 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #787 (line in Coconut source)
        if _coconut.isinstance(event, EventBeginElement):  #765 (line in Coconut source)
            _coconut_case_event_0 = event  #766 (line in Coconut source)
            return (state._replace(beginning=_coconut_case_event_0), [])  #766 (line in Coconut source)
        if _coconut.isinstance(event, EventContent):  #767 (line in Coconut source)
            content = _coconut.fields_of(EventContent)(event)[0]  #767 (line in Coconut source)
            _coconut_where_token_0 = (  #768 (line in Coconut source)
                TokenCDATA(content[0])  #769 (line in Coconut source)
                if settings.rsUseCDATA(content)  #770 (line in Coconut source)
                else TokenContent(content))  #771 (line in Coconut source)
            return (state, [_render_token(_coconut_where_token_0),])  #767 (line in Coconut source)

        if _coconut.isinstance(event, EventEndElement):  #773 (line in Coconut source)
            _coconut_case_name_7 = _coconut.fields_of(EventEndElement)(event)[0]  #773 (line in Coconut source)
            level, outer = state.levels or (_top, ())  #774 (line in Coconut source)
            return (  #775 (line in Coconut source)
                _Writing(outer, state.depth - 1, None),  #776 (line in Coconut source)
                [_render_token(TokenEndElement(_from_name(level, _coconut_case_name_7))),])  #777 (line in Coconut source)
        if _coconut.isinstance(event, EventComment):  #779 (line in Coconut source)
            _coconut_case_text_5 = _coconut.fields_of(EventComment)(event)[0]  #779 (line in Coconut source)
            return (state, [_render_token(TokenComment(_coconut_case_text_5)),])  #779 (line in Coconut source)
        if _coconut.isinstance(event, EventCDATA):  #780 (line in Coconut source)
            _coconut_case_text_6 = _coconut.fields_of(EventCDATA)(event)[0]  #780 (line in Coconut source)
            return (state, [_render_token(TokenCDATA(_coconut_case_text_6)),])  #780 (line in Coconut source)
        if _coconut.isinstance(event, EventInstruction):  #781 (line in Coconut source)
            instruction = _coconut.fields_of(EventInstruction)(event)[0]  #781 (line in Coconut source)
            return (state, [_render_token(TokenInstruction(instruction)),])  #782 (line in Coconut source)
        if _coconut.isinstance(event, EventBeginDoctype):  #784 (line in Coconut source)
            _coconut_case_name_8 = _coconut.fields_of(EventBeginDoctype)(event)[0]  #784 (line in Coconut source)
            external = _coconut.fields_of(EventBeginDoctype)(event)[1]  #784 (line in Coconut source)
            return (state, [_render_token(TokenDoctype(_coconut_case_name_8, external, [])),])  #785 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(EventBeginDocument, _coconut.typing.cast(EventBeginDocument, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #787 (line in Coconut source)
        if _coconut.is_instance(event, _coconut_case_instance_0):  #787 (line in Coconut source)
            return (  #788 (line in Coconut source)
                state,  #789 (line in Coconut source)
                [_render_token(_xml_declaration_token),] if settings.rsXMLDeclaration else [])  #790 (line in Coconut source)
        return (state, [])  #792 (line in Coconut source)


# (here, a level's prefixes are from namespaces to prefixes)


else:  #756 (line in Coconut source)
    @_coconut_match_params('0 settings, state, event', {"settings": 'RenderSettings', "state": '_Writing', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Writing, T.List[str]])'})  #756 (line in Coconut source)
    def _render_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #756 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #756 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #756 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #756 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #756 (line in Coconut source)
        if not _coconut_match_check_5:  #762 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #762 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("event" in _coconut_match_kwargs)):  #762 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #762 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("event")  #762 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, EventBeginElement):  #762 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_59  #762 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_60  #762 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #762 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #762 (line in Coconut source)
                        if not _coconut_match_kwargs:  #762 (line in Coconut source)
                            _coconut_match_check_5 = True  #762 (line in Coconut source)
            if _coconut_match_check_5:  #762 (line in Coconut source)
                state = _coconut_match_set_name_state  #762 (line in Coconut source)
                event = _coconut_match_set_name_event  #762 (line in Coconut source)

                return (state._replace(beginning=event), [])  #766 (line in Coconut source)

        if not _coconut_match_check_5:  #767 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #767 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #767 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #767 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #767 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2]  #767 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, EventContent):  #767 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #767 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #767 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_63[0]  #767 (line in Coconut source)
                        if not _coconut_match_kwargs:  #767 (line in Coconut source)
                            _coconut_match_check_5 = True  #767 (line in Coconut source)
            if _coconut_match_check_5:  #767 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #767 (line in Coconut source)
                state = _coconut_match_set_name_state  #767 (line in Coconut source)
                content = _coconut_match_set_name_content  #767 (line in Coconut source)

                _coconut_where_token_0 = (TokenCDATA(content[0])  #769 (line in Coconut source)
                    if settings.rsUseCDATA(content)  #770 (line in Coconut source)
                    else TokenContent(content))  #771 (line in Coconut source)
                return (state, [_render_token(_coconut_where_token_0),])  #767 (line in Coconut source)


        if not _coconut_match_check_5:  #773 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #773 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #773 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #773 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2]  #773 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, EventEndElement):  #773 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #773 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #773 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_65[0]  #773 (line in Coconut source)
                        if not _coconut_match_kwargs:  #773 (line in Coconut source)
                            _coconut_match_check_5 = True  #773 (line in Coconut source)
            if _coconut_match_check_5:  #773 (line in Coconut source)
                state = _coconut_match_set_name_state  #773 (line in Coconut source)
                name = _coconut_match_set_name_name  #773 (line in Coconut source)

                level, outer = state.levels or (_top, ())  #774 (line in Coconut source)
                return (_Writing(outer, state.depth - 1, None),  #776 (line in Coconut source)
                    [_render_token(TokenEndElement(_from_name(level, name))),])  #777 (line in Coconut source)

        if not _coconut_match_check_5:  #779 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #779 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #779 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #779 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2]  #779 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, EventComment):  #779 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #779 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #779 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_67[0]  #779 (line in Coconut source)
                        if not _coconut_match_kwargs:  #779 (line in Coconut source)
                            _coconut_match_check_5 = True  #779 (line in Coconut source)
            if _coconut_match_check_5:  #779 (line in Coconut source)
                state = _coconut_match_set_name_state  #779 (line in Coconut source)
                text = _coconut_match_set_name_text  #779 (line in Coconut source)

                return (state, [_render_token(TokenComment(text)),])  #779 (line in Coconut source)

        if not _coconut_match_check_5:  #780 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #780 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #780 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #780 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2]  #780 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, EventCDATA):  #780 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #780 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #780 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_69[0]  #780 (line in Coconut source)
                        if not _coconut_match_kwargs:  #780 (line in Coconut source)
                            _coconut_match_check_5 = True  #780 (line in Coconut source)
            if _coconut_match_check_5:  #780 (line in Coconut source)
                state = _coconut_match_set_name_state  #780 (line in Coconut source)
                text = _coconut_match_set_name_text  #780 (line in Coconut source)

                return (state, [_render_token(TokenCDATA(text)),])  #780 (line in Coconut source)

        if not _coconut_match_check_5:  #781 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #781 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #781 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #781 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[2]  #781 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, EventInstruction):  #781 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #781 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #781 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_71[0]  #781 (line in Coconut source)
                        if not _coconut_match_kwargs:  #781 (line in Coconut source)
                            _coconut_match_check_5 = True  #781 (line in Coconut source)
            if _coconut_match_check_5:  #781 (line in Coconut source)
                state = _coconut_match_set_name_state  #781 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #781 (line in Coconut source)

                return (state, [_render_token(TokenInstruction(instruction)),])  #782 (line in Coconut source)

        if not _coconut_match_check_5:  #784 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #784 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #784 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #784 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2]  #784 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, EventBeginDoctype):  #784 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, EventBeginDoctype, 'EventBeginDoctype', 2)  # type: _coconut_matched_fields  #784 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #784 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_73[0]  #784 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_73[1]  #784 (line in Coconut source)
                        if not _coconut_match_kwargs:  #784 (line in Coconut source)
                            _coconut_match_check_5 = True  #784 (line in Coconut source)
            if _coconut_match_check_5:  #784 (line in Coconut source)
                state = _coconut_match_set_name_state  #784 (line in Coconut source)
                name = _coconut_match_set_name_name  #784 (line in Coconut source)
                external = _coconut_match_set_name_external  #784 (line in Coconut source)

                return (state, [_render_token(TokenDoctype(name, external, [])),])  #785 (line in Coconut source)

        if not _coconut_match_check_5:  #787 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #787 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #787 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #787 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #787 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2]  #787 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, EventBeginDocument):  #787 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #787 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #787 (line in Coconut source)
                        if not _coconut_match_kwargs:  #787 (line in Coconut source)
                            _coconut_match_check_5 = True  #787 (line in Coconut source)
            if _coconut_match_check_5:  #787 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #787 (line in Coconut source)
                state = _coconut_match_set_name_state  #787 (line in Coconut source)

                return (state,  #789 (line in Coconut source)
                    [_render_token(_xml_declaration_token),] if settings.rsXMLDeclaration else [])  #790 (line in Coconut source)

        if not _coconut_match_check_5:  #792 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #792 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #792 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #792 (line in Coconut source)
                if not _coconut_match_kwargs:  #792 (line in Coconut source)
                    _coconut_match_check_5 = True  #792 (line in Coconut source)
            if _coconut_match_check_5:  #792 (line in Coconut source)
                state = _coconut_match_set_name_state  #792 (line in Coconut source)

                return (state, [])  #792 (line in Coconut source)






        if _coconut_match_check_5 is False:  #756 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_next', _coconut_match_args, _coconut_match_kwargs)  #756 (line in Coconut source)




def _from_name(level: _Level, name: Name) -> _TName:  #798 (line in Coconut source)
    """How to write the name of an element whose namespace has been declared."""  #799 (line in Coconut source)
    local, namespace = name.nameLocalName, name.nameNamespace  #800 (line in Coconut source)
    if namespace == Just(_XML_NAMESPACE):  #801 (line in Coconut source)
        return ("xml", local)  #802 (line in Coconut source)
    if (isinstance)(namespace, Just) and namespace != level.default:  #803 (line in Coconut source)
        return (level.prefixes[namespace.x], local)  #804 (line in Coconut source)
    return ("", local)  #805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_name)  #798 (line in Coconut source)


def _begin_token(  #808 (line in Coconut source)
    settings: RenderSettings,  #809 (line in Coconut source)
    state: _Writing,  #810 (line in Coconut source)
    event: EventBeginElement,  #811 (line in Coconut source)
    closed: bool) -> (  #812 (line in Coconut source)
    _coconut.typing.Tuple[Token, _Level]):  #813 (line in Coconut source)
    outer = state.levels[0] if state.levels else _top  #814 (line in Coconut source)
    own_level, name, own = _begin_name(outer, event.name)  #815 (line in Coconut source)
    unique = list(  #816 (line in Coconut source)
        {key: (key, value) for key, value in reversed(event.attributes)}.items())  #817 (line in Coconut source)
    level, attributes = reduce(  #819 (line in Coconut source)
        _add_attribute, [attribute for _, attribute in unique], (own_level, own))  #820 (line in Coconut source)
    present = {key for key, _ in attributes}  #822 (line in Coconut source)
# (the settings' namespaces are declared by the root)
    added = [] if state.levels else [  #824 (line in Coconut source)
        (prefix, uri)  #825 (line in Coconut source)
        for prefix, uri in settings.rsNamespaces  #826 (line in Coconut source)
        if ("xmlns", prefix) not in present]  #827 (line in Coconut source)
    declared: T.List[_TAttribute] = [  #829 (line in Coconut source)
        (("xmlns", prefix), [ContentText(uri),]) for prefix, uri in added]  #830 (line in Coconut source)
    return (  #832 (line in Coconut source)
        TokenBeginElement(  #833 (line in Coconut source)
            name,  #834 (line in Coconut source)
            declared + attributes,  #835 (line in Coconut source)
            closed,  #836 (line in Coconut source)
            2 + 4 * state.depth if settings.rsPretty else 0),  #837 (line in Coconut source)
        level._replace(  #839 (line in Coconut source)
            prefixes={**{uri: prefix for prefix, uri in added}, **level.prefixes}  #840 (line in Coconut source)
        ) if added else level)  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin_token)  #808 (line in Coconut source)


def _begin_name(level: _Level, name: Name) -> (_coconut.typing.Tuple[_Level, _TName, T.List[_TAttribute]]):  #845 (line in Coconut source)
    """How to write an element's name, and what that has to declare."""  #846 (line in Coconut source)
    local, namespace, prefix = name.nameLocalName, name.nameNamespace, name.namePrefix  #847 (line in Coconut source)
    if namespace == Just(_XML_NAMESPACE):  #848 (line in Coconut source)
        return (level, ("xml", local), [])  #849 (line in Coconut source)
    if namespace == level.default:  #850 (line in Coconut source)
        return (level, ("", local), [])  #851 (line in Coconut source)
    if not (isinstance)(namespace, Just):  #852 (line in Coconut source)
        return (level._replace(default=nothing), ("", local), [(("", "xmlns"), []),])  #853 (line in Coconut source)
    uri = namespace.x  #854 (line in Coconut source)
    if not (isinstance)(prefix, Just):  #855 (line in Coconut source)
        return (  #856 (line in Coconut source)
            level._replace(default=namespace),  #857 (line in Coconut source)
            ("", local),  #858 (line in Coconut source)
            [(("", "xmlns"), [ContentText(uri),]),])  #859 (line in Coconut source)
    if level.prefixes.get(uri) == prefix.x:  #861 (line in Coconut source)
        return (level, (prefix.x, local), [])  #862 (line in Coconut source)
    return (  #863 (line in Coconut source)
        level._replace(prefixes={**level.prefixes, uri: prefix.x}),  #864 (line in Coconut source)
        (prefix.x, local),  #865 (line in Coconut source)
        [(("xmlns", prefix.x), [ContentText(uri),]),])  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin_name)  #845 (line in Coconut source)


def _add_attribute(  #870 (line in Coconut source)
    at: (_coconut.typing.Tuple[_Level, T.List[_TAttribute]]),  #871 (line in Coconut source)
    attribute: (_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])) -> (  #872 (line in Coconut source)
    _coconut.typing.Tuple[_Level, T.List[_TAttribute]]):  #873 (line in Coconut source)
    """Puts an attribute before the others, and what it has to declare before that."""  #874 (line in Coconut source)
    (level, attributes), (name, value) = at, attribute  #875 (line in Coconut source)
    if not (isinstance)(name.nameNamespace, Just):  #876 (line in Coconut source)
        return (level, [(_split_name(name.nameLocalName), list(value)), *attributes])  #877 (line in Coconut source)
    uri = name.nameNamespace.x  #878 (line in Coconut source)
    if uri == _XML_NAMESPACE:  #879 (line in Coconut source)
        return (level, [(("xml", name.nameLocalName), list(value)), *attributes])  #880 (line in Coconut source)
    if uri in level.prefixes:  #881 (line in Coconut source)
        return (  #882 (line in Coconut source)
            level,  #883 (line in Coconut source)
            [((level.prefixes[uri], name.nameLocalName), list(value)), *attributes])  #884 (line in Coconut source)
    prefix = _unused(maybe("ns", ident, name.namePrefix), set(level.prefixes.values()))  #886 (line in Coconut source)
    return (  #887 (line in Coconut source)
        level._replace(prefixes={**level.prefixes, uri: prefix}), [  #888 (line in Coconut source)
            (("xmlns", prefix), [ContentText(uri),]),  #890 (line in Coconut source)
            ((prefix, name.nameLocalName), list(value)),  #891 (line in Coconut source)
            *attributes])  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_attribute)  #870 (line in Coconut source)


@_coconut_tco  #897 (line in Coconut source)
def _unused(prefix: str, used: T.Set[str]) -> str:  #897 (line in Coconut source)
    while True:  #897 (line in Coconut source)
        if prefix in used:  #898 (line in Coconut source)
            try:  #898 (line in Coconut source)
                _coconut_tre_check_0 = _unused is _coconut_recursive_func_2  #898 (line in Coconut source)
            except _coconut.NameError:  #898 (line in Coconut source)
                _coconut_tre_check_0 = False  #898 (line in Coconut source)
            if _coconut_tre_check_0:  #898 (line in Coconut source)
                (prefix, used,) = (prefix + "_", used,)  #898 (line in Coconut source)
                continue  #898 (line in Coconut source)
            else:  #898 (line in Coconut source)
                return _coconut_tail_call_of(_unused)(prefix + "_", used)  #898 (line in Coconut source)
        return prefix  #898 (line in Coconut source)
        return None  #897 (line in Coconut source)






_coconut_recursive_func_2 = _unused  #897 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unused)  #897 (line in Coconut source)


class _Layout(_coconut.typing.NamedTuple("_Layout", [("level", 'int'), ("beginning", '_coconut.typing.Optional[EventBeginElement]'), ("contents", 'T.Tuple[Content, ...]')])):  #906 (line in Coconut source)
    __slots__ = ()  #906 (line in Coconut source)
    _coconut_is_data = True  #906 (line in Coconut source)
    __match_args__ = ('level', 'beginning', 'contents')  #906 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #906 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #906 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #906 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #906 (line in Coconut source)
    def __eq__(self, other):  #906 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #906 (line in Coconut source)
    def __hash__(self):  #906 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #906 (line in Coconut source)
    if not TYPE_CHECKING:  #906 (line in Coconut source)
        level: int  #906 (line in Coconut source)
        beginning: _coconut.typing.Optional[EventBeginElement]  #906 (line in Coconut source)
        contents: T.Tuple[Content, ...]  #906 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #906 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #906 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #906 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #906 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #906 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, beginning, contents,) = _coconut.data_field_getters(3)  #906 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #906 (line in Coconut source)
    def __new__(cls,  #906 (line in Coconut source)
        level: int,  #907 (line in Coconut source)
        beginning: _coconut.typing.Optional[EventBeginElement]=None,  #908 (line in Coconut source)
        contents: T.Tuple[Content, ...]=()):  #909 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (level, beginning, contents))  #906 (line in Coconut source)
    if not TYPE_CHECKING:  #906 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #906 (line in Coconut source)
        _field_defaults = {"beginning": __new__.__defaults__[0], "contents": __new__.__defaults__[1]}  #906 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'beginning', 'contents'))  #906 (line in Coconut source)


_no_layout = _Layout(0)  #913 (line in Coconut source)
_newline = EventContent(ContentText("\n"))  #914 (line in Coconut source)


def _indented(level: int, events: _coconut.typing.Sequence[Event]) -> T.List[Event]:  #917 (line in Coconut source)
    return [EventContent(ContentText("    " * level)), *events, _newline]  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #917 (line in Coconut source)


def _words(text: str) -> str:  #922 (line in Coconut source)
    return " ".join(text.split())  #922 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #922 (line in Coconut source)


if TYPE_CHECKING:  #925 (line in Coconut source)
    def _tidied(content: Content) -> T.List[Event]:  #925 (line in Coconut source)
        """Text with its spaces and newlines each as one space, unless there's nothing else."""  #925 (line in Coconut source)

        _coconut_case_fields_15 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #928 (line in Coconut source)
        if _coconut.isinstance(content, ContentText):  #929 (line in Coconut source)
            text = _coconut.fields_of(ContentText)(content)[0]  #929 (line in Coconut source)
            return [EventContent(ContentText(words)) for words in [_words(text),] if words]  #929 (line in Coconut source)
        return [EventContent(content),]  #931 (line in Coconut source)


else:  #925 (line in Coconut source)
    @_coconut_match_params('0 content', {"content": 'Content', "return": 'T.List[Event]'})  #925 (line in Coconut source)
    def _tidied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #925 (line in Coconut source)
        """Text with its spaces and newlines each as one space, unless there's nothing else."""  #925 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #925 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #925 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #925 (line in Coconut source)
        if not _coconut_match_check_6:  #928 (line in Coconut source)
            if _coconut_match_args_len == 1:  #928 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #928 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, ContentText):  #928 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #928 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #928 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_77[0]  #928 (line in Coconut source)
                        if not _coconut_match_kwargs:  #928 (line in Coconut source)
                            _coconut_match_check_6 = True  #928 (line in Coconut source)
            if _coconut_match_check_6:  #928 (line in Coconut source)
                text = _coconut_match_set_name_text  #928 (line in Coconut source)

                return [EventContent(ContentText(words)) for words in [_words(text),] if words]  #929 (line in Coconut source)

        if not _coconut_match_check_6:  #931 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("content" in _coconut_match_kwargs)):  #931 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("content")  #931 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_78  #931 (line in Coconut source)
                if not _coconut_match_kwargs:  #931 (line in Coconut source)
                    _coconut_match_check_6 = True  #931 (line in Coconut source)
            if _coconut_match_check_6:  #931 (line in Coconut source)
                content = _coconut_match_set_name_content  #931 (line in Coconut source)

                return [EventContent(content),]  #931 (line in Coconut source)



        if _coconut_match_check_6 is False:  #925 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tidied', _coconut_match_args, _coconut_match_kwargs)  #925 (line in Coconut source)




if TYPE_CHECKING:  #934 (line in Coconut source)
    @_coconut_tco  #934 (line in Coconut source)
    def _prettify(state: _Layout, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Layout, T.List[Event]]):  #934 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #934 (line in Coconut source)
            if _coconut.isinstance(state, _Layout):  #934 (line in Coconut source)
                pass  #934 (line in Coconut source)
            else:  #934 (line in Coconut source)
                _coconut.match_must_be_total(state)  #934 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #936 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #939 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #947 (line in Coconut source)
        if _coconut.isinstance(event, EventContent):  #936 (line in Coconut source)
            _coconut_case_content_0 = _coconut.fields_of(EventContent)(event)[0]  #936 (line in Coconut source)
            if state.beginning is None:  #936 (line in Coconut source)
                return (state._replace(contents=(*state.contents, _coconut_case_content_0)), [])  #937 (line in Coconut source)
        if _coconut.isinstance(event, EventCDATA):  #939 (line in Coconut source)
            _coconut_case_state_0 = _coconut_sentinel  #939 (line in Coconut source)
            text = _coconut.fields_of(EventCDATA)(event)[0]  #939 (line in Coconut source)
            if _coconut_case_state_0.beginning is None:  #939 (line in Coconut source)
                return (_coconut_case_state_0._replace(contents=(*_coconut_case_state_0.contents, ContentText(text))), [])  #940 (line in Coconut source)
        if state.contents:  #941 (line in Coconut source)
            _coconut_where_tidied_0 = [tidy for content in state.contents for tidy in _tidied(content)]  #944 (line in Coconut source)
            _coconut_where_new_state_0, _coconut_where_events_0 = _prettify_next(state.level, event)  #945 (line in Coconut source)
            return (_coconut_where_new_state_0, [*(_indented(state.level, _coconut_where_tidied_0) if _coconut_where_tidied_0 else []), *_coconut_where_events_0])  #942 (line in Coconut source)

        if _coconut.isinstance(state, _Layout) and state.beginning is None and _coconut.bool():  #946 (line in Coconut source)
            _coconut_case_event_1 = _coconut_sentinel  #946 (line in Coconut source)
            _coconut_case_level_2 = state.level  #946 (line in Coconut source)
            return _prettify_next(_coconut_case_level_2, _coconut_case_event_1)  #946 (line in Coconut source)
        if _coconut.isinstance(state, _Layout) and _coconut.isinstance(event, EventEndElement):  #947 (line in Coconut source)
            _coconut_case_beginning_0 = _coconut_sentinel  #947 (line in Coconut source)
            _coconut_case_level_3 = state.level  #947 (line in Coconut source)
            _coconut_case_event_2 = event  #947 (line in Coconut source)
            return (_Layout(_coconut_case_level_3), _indented(_coconut_case_level_3, [_coconut_case_beginning_0, _coconut_case_event_2]))  #948 (line in Coconut source)
        if _coconut.isinstance(state, _Layout):  #949 (line in Coconut source)
            _coconut_case_beginning_1 = _coconut_case_event_3 = _coconut_sentinel  #949 (line in Coconut source)
            _coconut_case_level_4 = state.level  #950 (line in Coconut source)
            _coconut_where_new_state_1, _coconut_where_events_1 = _prettify(_Layout(_coconut_case_level_4 + 1), _coconut_case_event_3)  #952 (line in Coconut source)


            return (_coconut_where_new_state_1, [*_indented(_coconut_case_level_4, [_coconut_case_beginning_1,]), *_coconut_where_events_1])  #950 (line in Coconut source)

        raise _coconut.NotImplementedError  #934 (line in Coconut source)
else:  #934 (line in Coconut source)
    @_coconut_tco  #934 (line in Coconut source)
    @_coconut_match_params('0 state, event', {"state": '_Layout', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Layout, T.List[Event]])'})  #934 (line in Coconut source)
    def _prettify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #934 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #934 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #934 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #934 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #934 (line in Coconut source)
        if not _coconut_match_check_7:  #936 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #936 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #936 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1]  #936 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, EventContent):  #936 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #936 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #936 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_80[0]  #936 (line in Coconut source)
                        if not _coconut_match_kwargs:  #936 (line in Coconut source)
                            _coconut_match_check_7 = True  #936 (line in Coconut source)
            if _coconut_match_check_7:  #936 (line in Coconut source)
                state = _coconut_match_set_name_state  #936 (line in Coconut source)
                content = _coconut_match_set_name_content  #936 (line in Coconut source)
                if state.beginning is None:  #936 (line in Coconut source)

                    return (state._replace(contents=(*state.contents, content)), [])  #937 (line in Coconut source)
                else:  #936 (line in Coconut source)
                    _coconut_match_check_7 = False  #936 (line in Coconut source)

        if not _coconut_match_check_7:  #939 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #939 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #939 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[1]  #939 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, EventCDATA):  #939 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #939 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #939 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_82[0]  #939 (line in Coconut source)
                        if not _coconut_match_kwargs:  #939 (line in Coconut source)
                            _coconut_match_check_7 = True  #939 (line in Coconut source)
            if _coconut_match_check_7:  #939 (line in Coconut source)
                state = _coconut_match_set_name_state  #939 (line in Coconut source)
                text = _coconut_match_set_name_text  #939 (line in Coconut source)
                if state.beginning is None:  #939 (line in Coconut source)

                    return (state._replace(contents=(*state.contents, ContentText(text))), [])  #940 (line in Coconut source)
                else:  #939 (line in Coconut source)
                    _coconut_match_check_7 = False  #939 (line in Coconut source)

        if not _coconut_match_check_7:  #941 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #941 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #941 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #941 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #941 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_83  #941 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_84  #941 (line in Coconut source)
                if not _coconut_match_kwargs:  #941 (line in Coconut source)
                    _coconut_match_check_7 = True  #941 (line in Coconut source)
            if _coconut_match_check_7:  #941 (line in Coconut source)
                state = _coconut_match_set_name_state  #941 (line in Coconut source)
                event = _coconut_match_set_name_event  #941 (line in Coconut source)
                if state.contents:  #941 (line in Coconut source)

                    _coconut_where_tidied_0 = [tidy for content in state.contents for tidy in _tidied(content)]  #944 (line in Coconut source)
                    _coconut_where_new_state_0, _coconut_where_events_0 = _prettify_next(state.level, event)  #945 (line in Coconut source)
                    return (_coconut_where_new_state_0, [*(_indented(state.level, _coconut_where_tidied_0) if _coconut_where_tidied_0 else []), *_coconut_where_events_0])  #942 (line in Coconut source)

                else:  #941 (line in Coconut source)
                    _coconut_match_check_7 = False  #941 (line in Coconut source)

        if not _coconut_match_check_7:  #946 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #946 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #946 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0]  #946 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #946 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, _Layout):  #946 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_temp_85 if _coconut_type(_coconut_match_temp_85) is _Layout and _coconut.len(_coconut_match_temp_85) == 3 else _coconut_match_data_fields(_coconut_match_temp_85, _Layout, '_Layout', 3)  #946 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_86  #946 (line in Coconut source)
                    if (_coconut_match_temp_87 is not None) and (_coconut_match_temp_87[1] is None):  #946 (line in Coconut source)
                        _coconut_match_set_name_level = _coconut_match_temp_87[0]  #946 (line in Coconut source)
                        if not _coconut_match_kwargs:  #946 (line in Coconut source)
                            _coconut_match_check_7 = True  #946 (line in Coconut source)
            if _coconut_match_check_7:  #946 (line in Coconut source)
                level = _coconut_match_set_name_level  #946 (line in Coconut source)
                event = _coconut_match_set_name_event  #946 (line in Coconut source)

                return _coconut_tail_call_of(_prettify_next)(level, event)  #946 (line in Coconut source)

        if not _coconut_match_check_7:  #947 (line in Coconut source)
            if not TYPE_CHECKING:  #947 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], _Layout)) if 1 <= _coconut_match_args_len <= 2 else False  #947 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #947 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #947 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #947 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[0]  #947 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #947 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_88, _Layout)) and (_coconut.isinstance(_coconut_match_temp_89, EventEndElement)):  #947 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is _Layout and _coconut.len(_coconut_match_temp_88) == 3 else _coconut_match_data_fields(_coconut_match_temp_88, _Layout, '_Layout', 3)  #947 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_89  #947 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_89, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #947 (line in Coconut source)
                        if (_coconut_match_temp_90 is not None) and (_coconut_match_temp_91 is not None):  #947 (line in Coconut source)
                            _coconut_match_set_name_level = _coconut_match_temp_90[0]  #947 (line in Coconut source)
                            _coconut_match_set_name_beginning = _coconut_match_temp_90[1]  #947 (line in Coconut source)
                            if not _coconut_match_kwargs:  #947 (line in Coconut source)
                                _coconut_match_check_7 = True  #947 (line in Coconut source)
                if _coconut_match_check_7:  #947 (line in Coconut source)
                    level = _coconut_match_set_name_level  #947 (line in Coconut source)
                    beginning = _coconut_match_set_name_beginning  #947 (line in Coconut source)
                    event = _coconut_match_set_name_event  #947 (line in Coconut source)

                    return (_Layout(level), _indented(level, [beginning, event]))  #948 (line in Coconut source)

        if not _coconut_match_check_7:  #949 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #949 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #949 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #949 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0]  #949 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #949 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_92, _Layout):  #949 (line in Coconut source)
                        _coconut_match_temp_94 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is _Layout and _coconut.len(_coconut_match_temp_92) == 3 else _coconut_match_data_fields(_coconut_match_temp_92, _Layout, '_Layout', 3)  #949 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_93  #949 (line in Coconut source)
                        if _coconut_match_temp_94 is not None:  #949 (line in Coconut source)
                            _coconut_match_set_name_level = _coconut_match_temp_94[0]  #949 (line in Coconut source)
                            _coconut_match_set_name_beginning = _coconut_match_temp_94[1]  #949 (line in Coconut source)
                            if not _coconut_match_kwargs:  #949 (line in Coconut source)
                                _coconut_match_check_7 = True  #949 (line in Coconut source)
                if _coconut_match_check_7:  #949 (line in Coconut source)
                    level = _coconut_match_set_name_level  #949 (line in Coconut source)
                    beginning = _coconut_match_set_name_beginning  #949 (line in Coconut source)
                    event = _coconut_match_set_name_event  #949 (line in Coconut source)

                    _coconut_where_new_state_1, _coconut_where_events_1 = _prettify(_Layout(level + 1), event)  #952 (line in Coconut source)


                    return (_coconut_where_new_state_1, [*_indented(level, [beginning,]), *_coconut_where_events_1])  #950 (line in Coconut source)


        if _coconut_match_check_7 is False:  #934 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prettify', _coconut_match_args, _coconut_match_kwargs)  #934 (line in Coconut source)




if TYPE_CHECKING:  #955 (line in Coconut source)
    def _prettify_next(level: int, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Layout, T.List[Event]]):  #955 (line in Coconut source)

        _coconut_case_fields_19 = _coconut_match_fields(None, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #957 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #958 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #962 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #965 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #968 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, EventEndDoctype, 'EventEndDoctype', 0)  # type: _coconut_matched_fields  #968 (line in Coconut source)
        if _coconut.isinstance(event, EventBeginElement):  #957 (line in Coconut source)
            _coconut_case_event_4 = event  #957 (line in Coconut source)
            return (_Layout(level, _coconut_case_event_4), [])  #957 (line in Coconut source)
        if _coconut.isinstance(event, EventEndElement):  #958 (line in Coconut source)
            _coconut_case_event_5 = event  #959 (line in Coconut source)
            _coconut_where_outer_0 = max(0, level - 1)  #961 (line in Coconut source)
            return (_Layout(_coconut_where_outer_0), _indented(_coconut_where_outer_0, [_coconut_case_event_5,]))  #959 (line in Coconut source)

        if _coconut.isinstance(event, EventInstruction):  #962 (line in Coconut source)
            _coconut_case_event_6 = event  #963 (line in Coconut source)
            return (_Layout(level), _indented(level, [_coconut_case_event_6,]))  #963 (line in Coconut source)
        if _coconut.isinstance(event, EventComment):  #965 (line in Coconut source)
            text = _coconut.fields_of(EventComment)(event)[0]  #965 (line in Coconut source)
            return (_Layout(level), _indented(level, [EventComment(f" {_words(text)} "),]))  #966 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(EventBeginDocument, _coconut.typing.cast(EventBeginDocument, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #968 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(EventEndDoctype, _coconut.typing.cast(EventEndDoctype, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #968 (line in Coconut source)
        if (_coconut.is_instance(event, _coconut_case_instance_1) or  #970 (line in Coconut source)
            _coconut.is_instance(event, _coconut_case_instance_2)):  #971 (line in Coconut source)
            _coconut_case_event_7 = event  #971 (line in Coconut source)
            return (_Layout(level), [_coconut_case_event_7, _newline])  #971 (line in Coconut source)
        if event is None:  #972 (line in Coconut source)
            return (_Layout(level), [])  #972 (line in Coconut source)
        return (_Layout(level), [event,])  #973 (line in Coconut source)


else:  #955 (line in Coconut source)
    @_coconut_match_params('0 level, event', {"level": 'int', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Layout, T.List[Event]])'})  #955 (line in Coconut source)
    def _prettify_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #955 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #955 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #955 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #955 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #955 (line in Coconut source)
        if not _coconut_match_check_8:  #957 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #957 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #957 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #957 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #957 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, EventBeginElement):  #957 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_95  #957 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_96  #957 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_fields(_coconut_match_temp_96, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #957 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #957 (line in Coconut source)
                        if not _coconut_match_kwargs:  #957 (line in Coconut source)
                            _coconut_match_check_8 = True  #957 (line in Coconut source)
            if _coconut_match_check_8:  #957 (line in Coconut source)
                level = _coconut_match_set_name_level  #957 (line in Coconut source)
                event = _coconut_match_set_name_event  #957 (line in Coconut source)

                return (_Layout(level, event), [])  #957 (line in Coconut source)

        if not _coconut_match_check_8:  #958 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #958 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #958 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #958 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #958 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, EventEndElement):  #958 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_98  #958 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_99  #958 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_99, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #958 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #958 (line in Coconut source)
                        if not _coconut_match_kwargs:  #958 (line in Coconut source)
                            _coconut_match_check_8 = True  #958 (line in Coconut source)
            if _coconut_match_check_8:  #958 (line in Coconut source)
                level = _coconut_match_set_name_level  #958 (line in Coconut source)
                event = _coconut_match_set_name_event  #958 (line in Coconut source)

                _coconut_where_outer_0 = max(0, level - 1)  #961 (line in Coconut source)
                return (_Layout(_coconut_where_outer_0), _indented(_coconut_where_outer_0, [event,]))  #959 (line in Coconut source)


        if not _coconut_match_check_8:  #962 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #962 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #962 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #962 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #962 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, EventInstruction):  #962 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_101  #962 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_102  #962 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_fields(_coconut_match_temp_102, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #962 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #962 (line in Coconut source)
                        if not _coconut_match_kwargs:  #962 (line in Coconut source)
                            _coconut_match_check_8 = True  #962 (line in Coconut source)
            if _coconut_match_check_8:  #962 (line in Coconut source)
                level = _coconut_match_set_name_level  #962 (line in Coconut source)
                event = _coconut_match_set_name_event  #962 (line in Coconut source)

                return (_Layout(level), _indented(level, [event,]))  #963 (line in Coconut source)

        if not _coconut_match_check_8:  #965 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #965 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("level" not in _coconut_match_kwargs):  #965 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #965 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1]  #965 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, EventComment):  #965 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_fields(_coconut_match_temp_104, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #965 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #965 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_105[0]  #965 (line in Coconut source)
                        if not _coconut_match_kwargs:  #965 (line in Coconut source)
                            _coconut_match_check_8 = True  #965 (line in Coconut source)
            if _coconut_match_check_8:  #965 (line in Coconut source)
                level = _coconut_match_set_name_level  #965 (line in Coconut source)
                text = _coconut_match_set_name_text  #965 (line in Coconut source)

                return (_Layout(level), _indented(level, [EventComment(f" {_words(text)} "),]))  #966 (line in Coconut source)

        if not _coconut_match_check_8:  #968 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #968 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #968 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #968 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #968 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_106  #968 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_107  #968 (line in Coconut source)
                if not _coconut_match_kwargs:  #968 (line in Coconut source)
                    _coconut_match_check_8 = True  #968 (line in Coconut source)
            if _coconut_match_check_8:  #968 (line in Coconut source)
                _coconut_match_check_8 = False  #968 (line in Coconut source)
                if not _coconut_match_check_8:  #968 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_107, EventBeginDocument):  #968 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_match_fields(_coconut_match_temp_107, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #968 (line in Coconut source)
                        if _coconut_match_temp_108 is not None:  #968 (line in Coconut source)
                            _coconut_match_check_8 = True  #968 (line in Coconut source)

                if not _coconut_match_check_8:  #968 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_temp_107  #968 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_109, EventEndDoctype):  #968 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_match_fields(_coconut_match_temp_109, EventEndDoctype, 'EventEndDoctype', 0)  # type: _coconut_matched_fields  #968 (line in Coconut source)
                        if _coconut_match_temp_110 is not None:  #968 (line in Coconut source)
                            _coconut_match_check_8 = True  #968 (line in Coconut source)

            if _coconut_match_check_8:  #968 (line in Coconut source)
                level = _coconut_match_set_name_level  #968 (line in Coconut source)
                event = _coconut_match_set_name_event  #968 (line in Coconut source)

                return (_Layout(level), [event, _newline])  #971 (line in Coconut source)

        if not _coconut_match_check_8:  #972 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #972 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("level" not in _coconut_match_kwargs):  #972 (line in Coconut source)
                if _coconut_match_args[1] is None:  #972 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[0]  #972 (line in Coconut source)
                    if not _coconut_match_kwargs:  #972 (line in Coconut source)
                        _coconut_match_check_8 = True  #972 (line in Coconut source)
            if _coconut_match_check_8:  #972 (line in Coconut source)
                level = _coconut_match_set_name_level  #972 (line in Coconut source)

                return (_Layout(level), [])  #972 (line in Coconut source)

        if not _coconut_match_check_8:  #973 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #973 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #973 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #973 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #973 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_111  #973 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_112  #973 (line in Coconut source)
                if not _coconut_match_kwargs:  #973 (line in Coconut source)
                    _coconut_match_check_8 = True  #973 (line in Coconut source)
            if _coconut_match_check_8:  #973 (line in Coconut source)
                level = _coconut_match_set_name_level  #973 (line in Coconut source)
                event = _coconut_match_set_name_event  #973 (line in Coconut source)

                return (_Layout(level), [event,])  #973 (line in Coconut source)



        if _coconut_match_check_8 is False:  #955 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prettify_next', _coconut_match_args, _coconut_match_kwargs)  #955 (line in Coconut source)




if TYPE_CHECKING:  #976 (line in Coconut source)
    _Rendering = _coconut.TypeAliasType("_Rendering", '(_coconut.typing.Tuple[_Layout, _Writing])')  # type: _coconut.typing.TypeAlias  #976 (line in Coconut source)
else:  #976 (line in Coconut source)
    _Rendering = _coconut_type_alias('_Rendering', '(_coconut.typing.Tuple[_Layout, _Writing])', _coconut.globals())  #976 (line in Coconut source)



_no_rendering: _Rendering = (_no_layout, _no_writing)  #979 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #979 (line in Coconut source)


def _render(  #982 (line in Coconut source)
    settings: RenderSettings,  #983 (line in Coconut source)
    state: _Rendering,  #984 (line in Coconut source)
    event: _coconut.typing.Optional[Event]) -> (  #985 (line in Coconut source)
    _coconut.typing.Tuple[_Rendering, T.List[str]]):  #986 (line in Coconut source)
    """The text of an event, which can come later."""  #987 (line in Coconut source)
    layout, writing = state  #988 (line in Coconut source)
# (without a declaration, there's nothing at the beginning to put a newline after)
    pretty = settings.rsPretty and (  #990 (line in Coconut source)
        settings.rsXMLDeclaration or not (isinstance)(event, EventBeginDocument))  #991 (line in Coconut source)
    new_layout, events = (  #993 (line in Coconut source)
        _prettify(layout, event)  #994 (line in Coconut source)
        if pretty  #995 (line in Coconut source)
        else (layout, [] if event is None else [event,]))  #996 (line in Coconut source)
    pieces: T.List[_coconut.typing.Optional[Event]] = [*events, *([None,] if event is None else [])]  #998 (line in Coconut source)
    steps = list(  #999 (line in Coconut source)
        scan(lambda at, piece: _render_event(settings, at[0], piece), pieces, (writing, [])))  #1000 (line in Coconut source)
    return ((new_layout, steps[-1][0]), [text for _, texts in steps for text in texts])  #1002 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #982 (line in Coconut source)


def _render_events(settings: RenderSettings, events: _coconut.typing.Iterable[Event]) -> str:  #1005 (line in Coconut source)
    """A whole document."""  #1006 (line in Coconut source)
    return "".join(_transduce(_partial(_render, settings), _no_rendering, events))  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_events)  #1005 (line in Coconut source)


__all__ = [  #1010 (line in Coconut source)
    "ParseSettings", "RenderSettings", "DecodeEntities", "DecodeIllegalCharacters"]  #1011 (line in Coconut source)
