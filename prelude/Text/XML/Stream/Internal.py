#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8e09d3c3

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
class TokenCDATA(_coconut_union_Token, _coconut.typing.NamedTuple("TokenCDATA", [("text", 'str')]), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('text',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        text: str  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #95 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    Token = TokenXMLDeclaration | TokenInstruction | TokenBeginElement | TokenEndElement | TokenContent | TokenComment | TokenDoctype | TokenCDATA  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _coconut_union_Token.__union_variants__ = (TokenXMLDeclaration, TokenInstruction, TokenBeginElement, TokenEndElement, TokenContent, TokenComment, TokenDoctype, TokenCDATA)  #81 (line in Coconut source)
    _coconut_union_Token.__union__ = _coconut_union_Token  #81 (line in Coconut source)
    Token = _coconut_union_Token  #81 (line in Coconut source)

class _Malformed(Exception):  #98 (line in Coconut source)
    """What was expected at an index (this exception's arguments)."""  #99 (line in Coconut source)


_S = r"[ \t\r\n]*"  #102 (line in Coconut source)
_IDENT = r"[^&<>:?=\"'/;#\[\] \t\r\n]+"  #103 (line in Coconut source)
_NAME = f"{_IDENT}(?::{_IDENT})?"  #104 (line in Coconut source)
_QUOTED = r"""(?:"[^"]*"|'[^']*')"""  #105 (line in Coconut source)
_ATTRIBUTE = fr"""{_S}({_NAME}){_S}={_S}(?:"([^"<]*)"|'([^'<]*)')"""  #106 (line in Coconut source)
_ATTRIBUTES = fr"""((?:{_S}{_NAME}{_S}={_S}(?:"[^"<]*"|'[^'<]*'))*){_S}"""  #107 (line in Coconut source)
_DECLARATION = r"""<!--(?s:.*?)-->|<(?!!--)(?:[^\]<>"']|"[^"]*"|'[^']*')*>|[^\]<>]"""  #108 (line in Coconut source)
_ENTITY = fr"<!ENTITY{_S}(%{_S})?({_IDENT}){_S}({_QUOTED}){_S}>"  #109 (line in Coconut source)

_find_attributes = _re.compile(_ATTRIBUTE).findall  #111 (line in Coconut source)
_find_declared = _re.compile(f"{_ENTITY}|{_DECLARATION}").findall  #112 (line in Coconut source)
_begin = _re.compile(fr"<{_S}({_NAME}){_ATTRIBUTES}(/{_S})?>")  #113 (line in Coconut source)
_end = _re.compile(fr"</{_S}({_NAME}){_S}>")  #114 (line in Coconut source)
_xml_declaration = _re.compile(fr"<\?xml(?={_S}\?|[ \t\r\n]){_ATTRIBUTES}\?>(?:\r?\n)?")  #115 (line in Coconut source)
_instruction = _re.compile(fr"<\?({_IDENT}){_S}((?s:.*?))\?>")  #116 (line in Coconut source)
_comment = _re.compile(r"<!--((?s:.*?))-->")  #117 (line in Coconut source)
_cdata = _re.compile(r"<!\[CDATA\[((?s:.*?))\]\]>")  #118 (line in Coconut source)
_doctype = _re.compile(  #119 (line in Coconut source)
    fr"<!DOCTYPE{_S}({_NAME}){_S}(?:(PUBLIC){_S}({_QUOTED}){_S}({_QUOTED})|(SYSTEM){_S}({_QUOTED}))?{_S}"  #120 (line in Coconut source)
    + fr"(?:\[((?:{_DECLARATION})*)\]{_S})?>(?:\r?\n)?")  #121 (line in Coconut source)
_text = _re.compile(r"[^<&]+")  #123 (line in Coconut source)
_reference = _re.compile(fr"&(?:#x([0-9a-fA-F]+)|#([0-9]+)|({_NAME}));")  #124 (line in Coconut source)
_attribute_content = _re.compile(r"[^&]+|&[^;]*;?")  #125 (line in Coconut source)
# (a tag that hasn't ended yet, as opposed to one that never can)
_unfinished_tag = _re.compile(  #127 (line in Coconut source)
    r"""<(?:[^<>"']|"[^"<]*"|'[^'<]*')*(?:"[^"<]*|'[^'<]*)?\Z""")  #128 (line in Coconut source)
_unfinished_reference = _re.compile(r"&[^; \t\r\n<&]*\Z")  #130 (line in Coconut source)


def _split_name(name: str) -> _TName:  #133 (line in Coconut source)
    prefix, colon, local = name.partition(":")  #134 (line in Coconut source)
    return (prefix, local) if colon else ("", name)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_name)  #133 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _normal(text: str) -> str:  #138 (line in Coconut source)
    """Every end of a line as a newline."""  #139 (line in Coconut source)
    if "\r" in text:  #140 (line in Coconut source)
        return _coconut_tail_call_of(text.replace("\r\n", "\n").replace)("\r", "\n")  #140 (line in Coconut source)
    return text  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal)  #138 (line in Coconut source)


_own_entities = {"lt": "<", "gt": ">", "amp": "&", "quot": '"', "apos": "'"}  #143 (line in Coconut source)


def _is_valid(n: int) -> bool:  #146 (line in Coconut source)
    """Whether XML allows a character."""  #147 (line in Coconut source)
    return (  #148 (line in Coconut source)
        n in (0x9, 0xa, 0xd)  #149 (line in Coconut source)
        or 0x20 <= n <= 0xd7ff  #150 (line in Coconut source)
        or 0xe000 <= n <= 0xfffd  #151 (line in Coconut source)
        or 0x10000 <= n <= 0x10ffff)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_valid)  #146 (line in Coconut source)


def _reference_at(settings: ParseSettings, text: str, i: int) -> (_coconut.typing.Tuple[Content, int]):  #156 (line in Coconut source)
    """What a reference that starts at i stands for, and where it ends."""  #157 (line in Coconut source)
    found = _reference.match(text, i)  #158 (line in Coconut source)
    if not found:  #159 (line in Coconut source)
        raise _Malformed("reference", i)  #160 (line in Coconut source)
    hexadecimal, decimal, entity = found.groups()  #161 (line in Coconut source)
    if entity:  #162 (line in Coconut source)
        content = (  #163 (line in Coconut source)
            ContentText(_own_entities[entity])  #164 (line in Coconut source)
            if entity in _own_entities  #165 (line in Coconut source)
            else settings.psDecodeEntities(entity))  #166 (line in Coconut source)
        return (content, found.end())  #168 (line in Coconut source)
# (a number that's longer than any character's isn't worth reading)
    digits = (hexadecimal or decimal).lstrip("0")  #170 (line in Coconut source)
    n = int(digits or "0", 16 if hexadecimal else 10) if len(digits) < 9 else -1  #171 (line in Coconut source)
    _coconut_case_match_to_0 = Just(chr(n)) if _is_valid(n) else settings.psDecodeIllegalCharacters(n)  #172 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #173 (line in Coconut source)
    if TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_match_set_name_char = _coconut_sentinel  #173 (line in Coconut source)
        char = _coconut_sentinel  #173 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #173 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #173 (line in Coconut source)
            _coconut_match_set_name_char = _coconut_match_temp_0[0]  #173 (line in Coconut source)
            _coconut_case_match_check_0 = True  #173 (line in Coconut source)
    if _coconut_case_match_check_0:  #173 (line in Coconut source)
        char = _coconut_match_set_name_char  #173 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #173 (line in Coconut source)
        return (ContentText(char), found.end())  #174 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #175 (line in Coconut source)
        raise _Malformed(  #176 (line in Coconut source)
            f"Invalid character from {'hexadecimal' if hexadecimal else 'decimal'} character reference.",  #177 (line in Coconut source)
            i)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference_at)  #156 (line in Coconut source)


def _contents(settings: ParseSettings, value: str, i: int) -> T.List[Content]:  #182 (line in Coconut source)
    """An attribute's value, which starts at i."""  #183 (line in Coconut source)
    return [ContentText(_normal(value)),] if value and "&" not in value else [  #184 (line in Coconut source)
        ContentText(_normal(piece.group())) if piece.group()[0] != "&"  #185 (line in Coconut source)
        else _whole_reference(settings, piece.group(), i)  #186 (line in Coconut source)
        for piece in _attribute_content.finditer(value)]  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #182 (line in Coconut source)


def _whole_reference(settings: ParseSettings, piece: str, i: int) -> Content:  #191 (line in Coconut source)
    try:  #192 (line in Coconut source)
        return _reference_at(settings, piece, 0)[0]  #193 (line in Coconut source)
    except _Malformed as err:  #194 (line in Coconut source)
        raise _Malformed(err.args[0], i) from None  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_reference)  #191 (line in Coconut source)


def _attributes(settings: ParseSettings, text: str, i: int) -> T.List[_TAttribute]:  #198 (line in Coconut source)
    return [  #199 (line in Coconut source)
        (_split_name(name), _contents(settings, double or single, i))  #200 (line in Coconut source)
        for name, double, single in _find_attributes(text)  #201 (line in Coconut source)
        ] if text else []  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes)  #198 (line in Coconut source)


def _declared_entities(subset: _coconut.typing.Optional[str]) -> T.List[(_coconut.typing.Tuple[str, str])]:  #205 (line in Coconut source)
    return [(name, quoted[1:-1]) for parameter, name, quoted in _find_declared(subset or "") if name and not parameter]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declared_entities)  #205 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def _tag_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #210 (line in Coconut source)
    """The token that starts with a < at i, and where it ends, unless it isn't one."""  #211 (line in Coconut source)
    _coconut_case_match_to_1 = text[i + 1:i + 2]  #212 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #213 (line in Coconut source)
    if TYPE_CHECKING:  #213 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #213 (line in Coconut source)
    if _coconut_case_match_to_1 == "/":  #213 (line in Coconut source)
        _coconut_case_match_check_1 = True  #213 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #213 (line in Coconut source)
        return _coconut_tail_call_of(_found)(  #214 (line in Coconut source)
            _end.match(text, i), lambda found: TokenEndElement(_split_name(found[1])))  #215 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #217 (line in Coconut source)
        if _coconut_case_match_to_1 == "?":  #217 (line in Coconut source)
            _coconut_case_match_check_1 = True  #217 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #217 (line in Coconut source)
            return _coconut_tail_call_of(_instruction_at)(settings, text, i)  #218 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #219 (line in Coconut source)
        if TYPE_CHECKING:  #219 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #219 (line in Coconut source)
        if _coconut_case_match_to_1 == "!":  #219 (line in Coconut source)
            _coconut_case_match_check_1 = True  #219 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #219 (line in Coconut source)
            return _coconut_tail_call_of(_marked_at)(settings, text, i)  #220 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #221 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_begin.match(text, i), lambda found: (  #222 (line in Coconut source)
            TokenBeginElement(  #223 (line in Coconut source)
                _split_name(found[1]),  #224 (line in Coconut source)
                _attributes(settings, found[2], i),  #225 (line in Coconut source)
                bool(found[3]),  #226 (line in Coconut source)
                0)))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_at)  #210 (line in Coconut source)


def _found(found: _coconut.typing.Optional[_re.Match[str]], make: _coconut.typing.Callable[[_re.Match[str]], Token]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #232 (line in Coconut source)
    return None if found is None else (make(found), found.end())  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #232 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _instruction_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #236 (line in Coconut source)
    declaration = _xml_declaration.match(text, i)  #237 (line in Coconut source)
    if declaration:  #238 (line in Coconut source)
        return (  #239 (line in Coconut source)
            TokenXMLDeclaration(_attributes(settings, declaration[1], i)),  #240 (line in Coconut source)
            declaration.end())  #241 (line in Coconut source)
    found = _instruction.match(text, i)  #243 (line in Coconut source)
# (<?xml ...?> with something else in it isn't an instruction either)
    return _coconut_tail_call_of(_found)(  #245 (line in Coconut source)
        found if found and found[1] != "xml" else None,  #246 (line in Coconut source)
        lambda found: TokenInstruction(Instruction(found[1], found[2])))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_instruction_at)  #236 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _marked_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #251 (line in Coconut source)
    """The same, for one that starts with <!."""  #252 (line in Coconut source)
    if text.startswith("<!--", i):  #253 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_comment.match(text, i), lambda found: TokenComment(found[1]))  #254 (line in Coconut source)
    if text.startswith("<![CDATA[", i):  #255 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_cdata.match(text, i), lambda found: TokenCDATA(found[1]))  #256 (line in Coconut source)
    return _coconut_tail_call_of(_found)(_doctype.match(text, i), _coconut_partial(_doctype_token, settings))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marked_at)  #251 (line in Coconut source)


def _doctype_token(settings: ParseSettings, found: _re.Match[str]) -> Token:  #260 (line in Coconut source)
    name, public, public_id, public_uri, system, system_uri, subset = found.groups()  #261 (line in Coconut source)
    external: Maybe[ExternalID] = (  #262 (line in Coconut source)
        Just(PublicID(public_id[1:-1], public_uri[1:-1])) if public  #263 (line in Coconut source)
        else Just(SystemID(system_uri[1:-1])) if system  #264 (line in Coconut source)
        else nothing)  #265 (line in Coconut source)
    entities = (  #267 (line in Coconut source)
        [] if settings.psIgnoreInternalEntityDeclarations else _declared_entities(subset))  #268 (line in Coconut source)
    return TokenDoctype(name, external, entities)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doctype_token)  #260 (line in Coconut source)


def _token_at(settings: ParseSettings, text: str, i: int, at_end: bool) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #273 (line in Coconut source)
    """
    The token at i, and where it ends, or None if that depends on what comes
    next. Raises a _Malformed if there can't be one.
    """  #277 (line in Coconut source)
    if text[i] == "&":  #278 (line in Coconut source)
        if not at_end and _unfinished_reference.match(text, i):  #279 (line in Coconut source)
            return None  #280 (line in Coconut source)
        content, end = _reference_at(settings, text, i)  #281 (line in Coconut source)
        return (TokenContent(content), end)  #282 (line in Coconut source)
    if text[i] != "<":  #283 (line in Coconut source)
        found = _text.match(text, i)  #284 (line in Coconut source)
        if found is None or (found.end() == len(text) and not at_end):  #285 (line in Coconut source)
            return None  #286 (line in Coconut source)
        return (TokenContent(ContentText(_normal(found[0]))), found.end())  #287 (line in Coconut source)
    token = _tag_at(settings, text, i)  #288 (line in Coconut source)
# (the newline after some of them belongs to them)
    if token is None or (  #290 (line in Coconut source)
        token[1] == len(text)  #291 (line in Coconut source)
        and not at_end  #292 (line in Coconut source)
        and (isinstance)(token[0], (TokenXMLDeclaration, TokenDoctype))):  #293 (line in Coconut source)
        if at_end or (token is None and _cannot_end(text, i)):  #295 (line in Coconut source)
            raise _Malformed(_expected(text, i), i)  #296 (line in Coconut source)
        return None  #297 (line in Coconut source)
    return token  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token_at)  #273 (line in Coconut source)


def _cannot_end(text: str, i: int) -> bool:  #301 (line in Coconut source)
    """Whether a tag isn't one, whatever comes next."""  #302 (line in Coconut source)
    return text[i + 1:i + 2] not in ("", "!", "?") and not _unfinished_tag.match(text, i)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cannot_end)  #301 (line in Coconut source)


def _expected(text: str, i: int) -> str:  #306 (line in Coconut source)
    return ("close tag" if text.startswith("</", i)  #307 (line in Coconut source)
        else "instruction" if text.startswith("<?", i)  #308 (line in Coconut source)
        else "comment" if text.startswith("<!--", i)  #309 (line in Coconut source)
        else "CDATA" if text.startswith("<![", i)  #310 (line in Coconut source)
        else "DOCTYPE" if text.startswith("<!", i)  #311 (line in Coconut source)
        else "open tag")  #312 (line in Coconut source)


# Tokens from text. The state is the text that's left, and where it starts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #306 (line in Coconut source)


class _Unread(_coconut.typing.NamedTuple("_Unread", [("text", 'str'), ("position", 'Position')])):  #319 (line in Coconut source)
    __slots__ = ()  #319 (line in Coconut source)
    _coconut_is_data = True  #319 (line in Coconut source)
    __match_args__ = ('text', 'position')  #319 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #319 (line in Coconut source)
    def __eq__(self, other):  #319 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #319 (line in Coconut source)
    def __hash__(self):  #319 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #319 (line in Coconut source)
    if not TYPE_CHECKING:  #319 (line in Coconut source)
        text: str  #319 (line in Coconut source)
        position: Position  #319 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #319 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #319 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #319 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #319 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #319 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, position,) = _coconut.data_field_getters(2)  #319 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #319 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'position'))  #319 (line in Coconut source)
class _Failed(_coconut.typing.NamedTuple("_Failed", [("error", 'Exception')])):  #320 (line in Coconut source)
    __slots__ = ()  #320 (line in Coconut source)
    _coconut_is_data = True  #320 (line in Coconut source)
    __match_args__ = ('error',)  #320 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #320 (line in Coconut source)
    def __eq__(self, other):  #320 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #320 (line in Coconut source)
    def __hash__(self):  #320 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #320 (line in Coconut source)
    if not TYPE_CHECKING:  #320 (line in Coconut source)
        error: Exception  #320 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #320 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #320 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #320 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #320 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #320 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #320 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #320 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #320 (line in Coconut source)


_unread = _Unread("", Position(1, 1, 0))  #323 (line in Coconut source)


if TYPE_CHECKING:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def _tokenize(settings: ParseSettings, state: T.Any, chunk: _coconut.typing.Optional[str]) -> _Step:  #326 (line in Coconut source)
        """
    Reads tokens, each with where it is. When one's malformed, the ones before
    it still come out first, and then the next step raises.
    """  #326 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #326 (line in Coconut source)
            if _coconut.isinstance(state, _Failed) or _coconut.isinstance(state, _Unread):  #326 (line in Coconut source)
                pass  #326 (line in Coconut source)
            else:  #326 (line in Coconut source)
                _coconut.match_must_be_total(state)  #326 (line in Coconut source)
        if _coconut.isinstance(state, _Failed):  #332 (line in Coconut source)
            err = state.error  #332 (line in Coconut source)
            raise err  #333 (line in Coconut source)
        if _coconut.isinstance(state, _Unread):  #334 (line in Coconut source)
            text = state.text  #334 (line in Coconut source)
            position = state.position  #334 (line in Coconut source)
            return _tokens_from(settings, text + (chunk or ""), 0, position, chunk is None, ())  #335 (line in Coconut source)


        raise _coconut.NotImplementedError  #326 (line in Coconut source)
else:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    @_coconut_match_params('2 settings, state, chunk', {"settings": 'ParseSettings', "state": 'T.Any', "chunk": '_coconut.typing.Optional[str]', "return": '_Step'})  #330 (line in Coconut source)
    def _tokenize(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)
        """
    Reads tokens, each with where it is. When one's malformed, the ones before
    it still come out first, and then the next step raises.
    """  #326 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #326 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
        if not _coconut_match_check_0:  #332 (line in Coconut source)
            if _coconut_match_args_len == 3:  #332 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _Failed):  #332 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _Failed and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, _Failed, '_Failed', 1)  #332 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_2[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_0 = True  #332 (line in Coconut source)
            if _coconut_match_check_0:  #332 (line in Coconut source)
                err = _coconut_match_set_name_err  #332 (line in Coconut source)

                raise err  #333 (line in Coconut source)

        if not _coconut_match_check_0:  #334 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("settings" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("chunk" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #334 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #334 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("chunk")  #334 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, _Unread):  #334 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Unread and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, _Unread, '_Unread', 2)  #334 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_4  #334 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #334 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[0]  #334 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_5[1]  #334 (line in Coconut source)
                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                            _coconut_match_check_0 = True  #334 (line in Coconut source)
            if _coconut_match_check_0:  #334 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #334 (line in Coconut source)
                text = _coconut_match_set_name_text  #334 (line in Coconut source)
                position = _coconut_match_set_name_position  #334 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #334 (line in Coconut source)

                return _coconut_tail_call_of(_tokens_from)(settings, text + (chunk or ""), 0, position, chunk is None, ())  #335 (line in Coconut source)



        if _coconut_match_check_0 is False:  #326 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tokenize:', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)




@_coconut_tco  #338 (line in Coconut source)
def _tokens_from(  #338 (line in Coconut source)
    settings: ParseSettings,  #339 (line in Coconut source)
    text: str,  #340 (line in Coconut source)
    i: int,  #341 (line in Coconut source)
    position: Position,  #342 (line in Coconut source)
    at_end: bool,  #343 (line in Coconut source)
    found: T.Any  #344 (line in Coconut source)
    ) -> _Step:  #345 (line in Coconut source)
    while True:  #338 (line in Coconut source)
        if i == len(text):  #346 (line in Coconut source)
            return (_Unread("", position), _in_order(found))  #347 (line in Coconut source)
        try:  #348 (line in Coconut source)
            token = _token_at(settings, text, i, at_end)  #349 (line in Coconut source)
        except _Malformed as err:  #350 (line in Coconut source)
            failure = ParseError([err.args[0],], "Failed reading", position)  #351 (line in Coconut source)
            return (_Failed(failure), _in_order(found))  #352 (line in Coconut source)
        if token is None:  #353 (line in Coconut source)
            return (_Unread(text[i:], position), _in_order(found))  #354 (line in Coconut source)
        end = position.after(text[i:token[1]])  #355 (line in Coconut source)
        try:  #356 (line in Coconut source)
            _coconut_tre_check_0 = _tokens_from is _coconut_recursive_func_0  #356 (line in Coconut source)
        except _coconut.NameError:  #356 (line in Coconut source)
            _coconut_tre_check_0 = False  #356 (line in Coconut source)
        if _coconut_tre_check_0:  #356 (line in Coconut source)
            (settings, text, i, position, at_end, found,) = (  #356 (line in Coconut source)
                settings,  #357 (line in Coconut source)
                text,  #358 (line in Coconut source)
                token[1],  #359 (line in Coconut source)
                end,  #360 (line in Coconut source)
                at_end,  #361 (line in Coconut source)
                ((PositionRange(position, end), token[0]), found),)  #362 (line in Coconut source)
            continue  #356 (line in Coconut source)
        else:  #356 (line in Coconut source)
            return _coconut_tail_call_of(_tokens_from)(  #356 (line in Coconut source)
                settings,  #357 (line in Coconut source)
                text,  #358 (line in Coconut source)
                token[1],  #359 (line in Coconut source)
                end,  #360 (line in Coconut source)
                at_end,  #361 (line in Coconut source)
                ((PositionRange(position, end), token[0]), found))  #362 (line in Coconut source)
        return None  #338 (line in Coconut source)


_coconut_recursive_func_0 = _tokens_from  #338 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens_from)  #338 (line in Coconut source)


def _in_order(linked: T.Any) -> T.List[T.Any]:  #366 (line in Coconut source)
    return list(  #366 (line in Coconut source)
        unfold(lambda cell: cell or None, linked)  #367 (line in Coconut source)
        )[::-1]  #368 (line in Coconut source)


# Events from tokens. The state is the entities that have been declared, and the namespaces of
# each element that's open, innermost first:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #366 (line in Coconut source)


class _Level(_coconut.typing.NamedTuple("_Level", [("default", 'Maybe[str]'), ("prefixes", 'T.Mapping[str, str]')])):  #375 (line in Coconut source)
    __slots__ = ()  #375 (line in Coconut source)
    _coconut_is_data = True  #375 (line in Coconut source)
    __match_args__ = ('default', 'prefixes')  #375 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #375 (line in Coconut source)
    def __eq__(self, other):  #375 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #375 (line in Coconut source)
    def __hash__(self):  #375 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #375 (line in Coconut source)
    if not TYPE_CHECKING:  #375 (line in Coconut source)
        default: Maybe[str]  #375 (line in Coconut source)
        prefixes: T.Mapping[str, str]  #375 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #375 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #375 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #375 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #375 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #375 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default, prefixes,) = _coconut.data_field_getters(2)  #375 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #375 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('default', 'prefixes'))  #375 (line in Coconut source)


_top = _Level(nothing, {})  #378 (line in Coconut source)
_XML_NAMESPACE = "http://www.w3.org/XML/1998/namespace"  #379 (line in Coconut source)


def _is_xmlns(name: _TName) -> bool:  #382 (line in Coconut source)
    return name[0] == "xmlns" or name == ("", "xmlns")  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_xmlns)  #382 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def _declare(level: _Level, attribute: _TAttribute) -> _Level:  #385 (line in Coconut source)
    (prefix, local), value = attribute  #386 (line in Coconut source)
    namespace = _flat(value)  #387 (line in Coconut source)
    if prefix:  #388 (line in Coconut source)
        return _coconut_tail_call_of(level._replace)(prefixes={**level.prefixes, local: namespace})  #389 (line in Coconut source)
    return _coconut_tail_call_of(level._replace)(default=Just(namespace) if namespace else nothing)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declare)  #385 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _to_name(is_attribute: bool, level: _Level, name: _TName) -> Name:  #393 (line in Coconut source)
    prefix, local = name  #394 (line in Coconut source)
    if not prefix:  #395 (line in Coconut source)
        return _coconut_tail_call_of(_name)(  #396 (line in Coconut source)
            local,  #397 (line in Coconut source)
            None if is_attribute or not (isinstance)(level.default, Just) else level.default.x,  #398 (line in Coconut source)
            None)  #399 (line in Coconut source)
    return _coconut_tail_call_of(_name)(  #401 (line in Coconut source)
        local, _XML_NAMESPACE if prefix == "xml" else level.prefixes.get(prefix), prefix)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_name)  #393 (line in Coconut source)


@_lru_cache(1024)  #406 (line in Coconut source)
@_coconut_tco  #407 (line in Coconut source)
def _name(local: str, namespace: _coconut.typing.Optional[str], prefix: _coconut.typing.Optional[str]) -> Name:  #407 (line in Coconut source)
    """A document's names are mostly the same ones, so this saves memory."""  #408 (line in Coconut source)
    return _coconut_tail_call_of(Name)(  #409 (line in Coconut source)
        local,  #410 (line in Coconut source)
        nothing if namespace is None else Just(namespace),  #411 (line in Coconut source)
        nothing if prefix is None else Just(prefix))  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #406 (line in Coconut source)


if TYPE_CHECKING:  #416 (line in Coconut source)
    def _token_to_events(settings: ParseSettings, entities: T.Any, levels: T.Any, token: Token) -> (_coconut.typing.Tuple[T.Any, T.Any, T.List[Event]]):  #416 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #416 (line in Coconut source)
            if _coconut.isinstance(token, TokenBeginElement) or _coconut.isinstance(token, TokenEndElement) or _coconut.isinstance(token, TokenDoctype) or _coconut.isinstance(token, TokenComment) or _coconut.isinstance(token, TokenCDATA) or _coconut.isinstance(token, TokenInstruction) or _coconut.isinstance(token, TokenXMLDeclaration):  #416 (line in Coconut source)
                pass  #416 (line in Coconut source)
            elif _coconut.isinstance(token, TokenContent):  #416 (line in Coconut source)
                _coconut.match_unhandled(token)  #416 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = token[0]  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ContentText, 1)[0] or ContentText) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ContentEntity, 1)[0] or ContentEntity):  #416 (line in Coconut source)
                    pass  #416 (line in Coconut source)
                else:  #416 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #416 (line in Coconut source)
            else:  #416 (line in Coconut source)
                _coconut.match_must_be_total(token)  #416 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #418 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #446 (line in Coconut source)
        if _coconut.isinstance(token, TokenContent) and _coconut.isinstance(token.content, ContentText) and _coconut.bool():  #422 (line in Coconut source)
            _coconut_case_token_0 = token  #423 (line in Coconut source)
            return (entities, levels, [EventContent(_coconut_case_token_0.content),])  #423 (line in Coconut source)
        if _coconut.isinstance(token, TokenBeginElement):  #424 (line in Coconut source)
            _coconut_case_name_0 = token.name  #424 (line in Coconut source)
            attributes = token.attributes  #424 (line in Coconut source)
            closed = token.closed  #424 (line in Coconut source)
            _coconut_case_declared_0 = [attribute for attribute in attributes if _is_xmlns(attribute[0])]  #425 (line in Coconut source)
            _coconut_case_level_0 = reduce(_declare, _coconut_case_declared_0, levels[0] if levels else _top)  #426 (line in Coconut source)
            event_name = _to_name(False, _coconut_case_level_0, _coconut_case_name_0)  #427 (line in Coconut source)
            kept = attributes if settings.psRetainNamespaces or not _coconut_case_declared_0 else [  #428 (line in Coconut source)
                attribute for attribute in attributes if not _is_xmlns(attribute[0])]  #429 (line in Coconut source)
            begin = EventBeginElement(event_name, [(  #431 (line in Coconut source)
                    Name(f"xmlns:{key[1]}") if key[0] == "xmlns" else _to_name(  #433 (line in Coconut source)
                        True, _coconut_case_level_0, key),  #434 (line in Coconut source)
                    _resolved(settings, entities, value) if entities else value)  #436 (line in Coconut source)
                for key, value in kept])  #438 (line in Coconut source)
            if closed:  #440 (line in Coconut source)
                return (entities, levels, [begin, EventEndElement(event_name)])  #441 (line in Coconut source)
            return (entities, (_coconut_case_level_0, levels), [begin,])  #442 (line in Coconut source)
        if _coconut.isinstance(token, TokenEndElement):  #443 (line in Coconut source)
            _coconut_case_name_1 = token.name  #443 (line in Coconut source)
            _coconut_case_level_1, outer = levels or (_top, ())  #444 (line in Coconut source)
            return (entities, outer, [EventEndElement(_to_name(False, _coconut_case_level_1, _coconut_case_name_1)),])  #445 (line in Coconut source)
        if _coconut.isinstance(token, TokenContent) and _coconut.isinstance(token.content, ContentEntity) and _coconut.bool():  #446 (line in Coconut source)
            _coconut_case_token_1 = _coconut_sentinel  #446 (line in Coconut source)
            _coconut_case_name_2 = _coconut.fields_of(ContentEntity)(token.content)[0]  #446 (line in Coconut source)
            expanded = _expand(settings, entities, [_coconut_case_token_1,]) if _coconut_case_name_2 in entities else None  #447 (line in Coconut source)
            if expanded is None:  #448 (line in Coconut source)
                return (entities, levels, [EventContent(_coconut_case_token_1.content),])  #449 (line in Coconut source)
            inner_levels, events = _events_of(settings, levels, expanded)  #450 (line in Coconut source)
            return (entities, inner_levels, events)  #451 (line in Coconut source)
        if _coconut.isinstance(token, TokenDoctype):  #452 (line in Coconut source)
            _coconut_case_name_3 = token.name  #452 (line in Coconut source)
            external = token.external  #452 (line in Coconut source)
            _coconut_case_declared_1 = token.entities  #452 (line in Coconut source)
            return (  #453 (line in Coconut source)
                {**dict(reversed(_coconut_case_declared_1)), **entities},  #454 (line in Coconut source)
                levels,  #455 (line in Coconut source)
                [EventBeginDoctype(_coconut_case_name_3, external), EventEndDoctype()])  #456 (line in Coconut source)
        if _coconut.isinstance(token, TokenComment):  #458 (line in Coconut source)
            _coconut_case_text_0 = token.text  #459 (line in Coconut source)
            return (entities, levels, [EventComment(_coconut_case_text_0),])  #459 (line in Coconut source)
        if _coconut.isinstance(token, TokenCDATA):  #461 (line in Coconut source)
            _coconut_case_text_1 = token.text  #461 (line in Coconut source)
            return (entities, levels, [EventCDATA(_coconut_case_text_1),])  #461 (line in Coconut source)
        if _coconut.isinstance(token, TokenInstruction):  #462 (line in Coconut source)
            instruction = token.instruction  #462 (line in Coconut source)
            return (entities, levels, [EventInstruction(instruction),])  #463 (line in Coconut source)
        if _coconut.isinstance(token, TokenXMLDeclaration):  #465 (line in Coconut source)
            return (entities, levels, [])  #465 (line in Coconut source)


        raise _coconut.NotImplementedError  #416 (line in Coconut source)
else:  #416 (line in Coconut source)
    @_coconut_match_params('0 settings, entities, levels, token', {"settings": 'ParseSettings', "entities": 'T.Any', "levels": 'T.Any', "token": 'Token', "return": '(_coconut.typing.Tuple[T.Any, T.Any, T.List[Event]])'})  #416 (line in Coconut source)
    def _token_to_events(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #416 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #416 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #416 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #416 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #416 (line in Coconut source)
        if not _coconut_match_check_1:  #418 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #418 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("entities" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("levels" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("token" in _coconut_match_kwargs)):  #418 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entities")  #418 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("levels")  #418 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("token")  #418 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TokenContent):  #418 (line in Coconut source)
                    _coconut_match_set_name_entities = _coconut_match_temp_6  #418 (line in Coconut source)
                    _coconut_match_set_name_levels = _coconut_match_temp_7  #418 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_8  #418 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TokenContent and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, TokenContent, 'TokenContent', 1)  #418 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #418 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #418 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, ContentText):  #418 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #418 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #418 (line in Coconut source)
                                if not _coconut_match_kwargs:  #418 (line in Coconut source)
                                    _coconut_match_check_1 = True  #418 (line in Coconut source)
            if _coconut_match_check_1:  #418 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #418 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #418 (line in Coconut source)
                token = _coconut_match_set_name_token  #418 (line in Coconut source)

                return (entities, levels, [EventContent(token.content),])  #423 (line in Coconut source)

        if not _coconut_match_check_1:  #424 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #424 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #424 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #424 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #424 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #424 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3]  #424 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, TokenBeginElement):  #424 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is TokenBeginElement and _coconut.len(_coconut_match_temp_12) == 4 else _coconut_match_data_fields(_coconut_match_temp_12, TokenBeginElement, 'TokenBeginElement', 4)  #424 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #424 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #424 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_13[1]  #424 (line in Coconut source)
                        _coconut_match_set_name_closed = _coconut_match_temp_13[2]  #424 (line in Coconut source)
                        if not _coconut_match_kwargs:  #424 (line in Coconut source)
                            _coconut_match_check_1 = True  #424 (line in Coconut source)
            if _coconut_match_check_1:  #424 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #424 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #424 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #424 (line in Coconut source)
                name = _coconut_match_set_name_name  #424 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #424 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #424 (line in Coconut source)

                declared = [attribute for attribute in attributes if _is_xmlns(attribute[0])]  #425 (line in Coconut source)
                level = reduce(_declare, declared, levels[0] if levels else _top)  #426 (line in Coconut source)
                event_name = _to_name(False, level, name)  #427 (line in Coconut source)
                kept = attributes if settings.psRetainNamespaces or not declared else [  #428 (line in Coconut source)
                    attribute for attribute in attributes if not _is_xmlns(attribute[0])]  #429 (line in Coconut source)
                begin = EventBeginElement(event_name, [(  #431 (line in Coconut source)
                        Name(f"xmlns:{key[1]}") if key[0] == "xmlns" else _to_name(  #433 (line in Coconut source)
                            True, level, key),  #434 (line in Coconut source)
                        _resolved(settings, entities, value) if entities else value)  #436 (line in Coconut source)
                    for key, value in kept])  #438 (line in Coconut source)
                if closed:  #440 (line in Coconut source)
                    return (entities, levels, [begin, EventEndElement(event_name)])  #441 (line in Coconut source)
                return (entities, (level, levels), [begin,])  #442 (line in Coconut source)

        if not _coconut_match_check_1:  #443 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #443 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #443 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #443 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #443 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3]  #443 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, TokenEndElement):  #443 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is TokenEndElement and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, TokenEndElement, 'TokenEndElement', 1)  #443 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #443 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #443 (line in Coconut source)
                        if not _coconut_match_kwargs:  #443 (line in Coconut source)
                            _coconut_match_check_1 = True  #443 (line in Coconut source)
            if _coconut_match_check_1:  #443 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #443 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #443 (line in Coconut source)
                name = _coconut_match_set_name_name  #443 (line in Coconut source)

                level, outer = levels or (_top, ())  #444 (line in Coconut source)
                return (entities, outer, [EventEndElement(_to_name(False, level, name)),])  #445 (line in Coconut source)

        if not _coconut_match_check_1:  #446 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #446 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("settings" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("entities" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("levels" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("token" in _coconut_match_kwargs)):  #446 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("settings")  #446 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entities")  #446 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("levels")  #446 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("token")  #446 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, TokenContent):  #446 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_temp_16  #446 (line in Coconut source)
                    _coconut_match_set_name_entities = _coconut_match_temp_17  #446 (line in Coconut source)
                    _coconut_match_set_name_levels = _coconut_match_temp_18  #446 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_19  #446 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is TokenContent and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, TokenContent, 'TokenContent', 1)  #446 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #446 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20[0]  #446 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_21, ContentEntity):  #446 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #446 (line in Coconut source)
                            if _coconut_match_temp_22 is not None:  #446 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_22[0]  #446 (line in Coconut source)
                                if not _coconut_match_kwargs:  #446 (line in Coconut source)
                                    _coconut_match_check_1 = True  #446 (line in Coconut source)
            if _coconut_match_check_1:  #446 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #446 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #446 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #446 (line in Coconut source)
                token = _coconut_match_set_name_token  #446 (line in Coconut source)
                name = _coconut_match_set_name_name  #446 (line in Coconut source)

                expanded = _expand(settings, entities, [token,]) if name in entities else None  #447 (line in Coconut source)
                if expanded is None:  #448 (line in Coconut source)
                    return (entities, levels, [EventContent(token.content),])  #449 (line in Coconut source)
                inner_levels, events = _events_of(settings, levels, expanded)  #450 (line in Coconut source)
                return (entities, inner_levels, events)  #451 (line in Coconut source)

        if not _coconut_match_check_1:  #452 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #452 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #452 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #452 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #452 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3]  #452 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, TokenDoctype):  #452 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is TokenDoctype and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, TokenDoctype, 'TokenDoctype', 3)  #452 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #452 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #452 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_24[1]  #452 (line in Coconut source)
                        _coconut_match_set_name_declared = _coconut_match_temp_24[2]  #452 (line in Coconut source)
                        if not _coconut_match_kwargs:  #452 (line in Coconut source)
                            _coconut_match_check_1 = True  #452 (line in Coconut source)
            if _coconut_match_check_1:  #452 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #452 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #452 (line in Coconut source)
                name = _coconut_match_set_name_name  #452 (line in Coconut source)
                external = _coconut_match_set_name_external  #452 (line in Coconut source)
                declared = _coconut_match_set_name_declared  #452 (line in Coconut source)

                return ({**dict(reversed(declared)), **entities},  #454 (line in Coconut source)
                    levels,  #455 (line in Coconut source)
                    [EventBeginDoctype(name, external), EventEndDoctype()])  #456 (line in Coconut source)

        if not _coconut_match_check_1:  #458 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #458 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #458 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #458 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #458 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3]  #458 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, TokenComment):  #458 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is TokenComment and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, TokenComment, 'TokenComment', 1)  #458 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #458 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_26[0]  #458 (line in Coconut source)
                        if not _coconut_match_kwargs:  #458 (line in Coconut source)
                            _coconut_match_check_1 = True  #458 (line in Coconut source)
            if _coconut_match_check_1:  #458 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #458 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #458 (line in Coconut source)
                text = _coconut_match_set_name_text  #458 (line in Coconut source)

                return (entities, levels, [EventComment(text),])  #459 (line in Coconut source)

        if not _coconut_match_check_1:  #461 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #461 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #461 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #461 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #461 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3]  #461 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, TokenCDATA):  #461 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is TokenCDATA and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, TokenCDATA, 'TokenCDATA', 1)  #461 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #461 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_28[0]  #461 (line in Coconut source)
                        if not _coconut_match_kwargs:  #461 (line in Coconut source)
                            _coconut_match_check_1 = True  #461 (line in Coconut source)
            if _coconut_match_check_1:  #461 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #461 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #461 (line in Coconut source)
                text = _coconut_match_set_name_text  #461 (line in Coconut source)

                return (entities, levels, [EventCDATA(text),])  #461 (line in Coconut source)

        if not _coconut_match_check_1:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #462 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #462 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #462 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #462 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3]  #462 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, TokenInstruction):  #462 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is TokenInstruction and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, TokenInstruction, 'TokenInstruction', 1)  #462 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #462 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_30[0]  #462 (line in Coconut source)
                        if not _coconut_match_kwargs:  #462 (line in Coconut source)
                            _coconut_match_check_1 = True  #462 (line in Coconut source)
            if _coconut_match_check_1:  #462 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #462 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #462 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #462 (line in Coconut source)

                return (entities, levels, [EventInstruction(instruction),])  #463 (line in Coconut source)

        if not _coconut_match_check_1:  #465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #465 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #465 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #465 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #465 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3]  #465 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, TokenXMLDeclaration):  #465 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is TokenXMLDeclaration and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, TokenXMLDeclaration, 'TokenXMLDeclaration', 1)  #465 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #465 (line in Coconut source)
                        if not _coconut_match_kwargs:  #465 (line in Coconut source)
                            _coconut_match_check_1 = True  #465 (line in Coconut source)
            if _coconut_match_check_1:  #465 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #465 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #465 (line in Coconut source)

                return (entities, levels, [])  #465 (line in Coconut source)



        if _coconut_match_check_1 is False:  #416 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_to_events:', _coconut_match_args, _coconut_match_kwargs)  #416 (line in Coconut source)




def _events_of(settings: ParseSettings, levels: T.Any, tokens: _coconut.typing.Iterable[Token]) -> (_coconut.typing.Tuple[T.Any, T.List[Event]]):  #468 (line in Coconut source)
    """The events of what an entity stands for."""  #469 (line in Coconut source)
    states = list(  #470 (line in Coconut source)
        scan(  #471 (line in Coconut source)
            lambda at, token: _token_to_events(settings, {}, at[1], token),  #472 (line in Coconut source)
            tokens,  #473 (line in Coconut source)
            ({}, levels, [])))  #474 (line in Coconut source)
    return (states[-1][1], [event for _, _, events in states for event in events])  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_events_of)  #468 (line in Coconut source)


def _resolved(  #480 (line in Coconut source)
    settings: ParseSettings,  #481 (line in Coconut source)
    entities: T.Any,  #482 (line in Coconut source)
    value: T.List[Content]  #483 (line in Coconut source)
    ) -> T.List[Content]:  #484 (line in Coconut source)
    """An attribute's value, with what its entities stand for."""  #485 (line in Coconut source)
    return [  #486 (line in Coconut source)
        token.content  #487 (line in Coconut source)
        for content in value  #488 (line in Coconut source)
        for token in (lambda _coconut_x: ([  #489 (line in Coconut source)
            TokenContent(content),] if _coconut_x is None else _coconut_x))(  #490 (line in Coconut source)
        _expand(settings, entities, [TokenContent(content),])) if  #489 (line in Coconut source)
        (isinstance)(token, TokenContent)  #492 (line in Coconut source)
        ] if any(((isinstance)(content, ContentEntity) for content in value)) else value  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #480 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def _expand(  #496 (line in Coconut source)
    settings: ParseSettings,  #497 (line in Coconut source)
    entities: T.Any,  #498 (line in Coconut source)
    tokens: T.List[Token]) -> _coconut.typing.Optional[T.List[Token]]:  #499 (line in Coconut source)
    """
    What there is instead of the entities in some tokens, or None if one isn't
    known, isn't well formed, or comes to too much. Each entity that's
    replaced counts, so an entity that has itself in it does too.
    """  #505 (line in Coconut source)

    @_coconut_tco  #507 (line in Coconut source)
    def go(waiting: T.Any, size: int, found: T.Any) -> _coconut.typing.Optional[T.List[Token]]:  #507 (line in Coconut source)
        while True:  #507 (line in Coconut source)
            if size > settings.psEntityExpansionSizeLimit:  #508 (line in Coconut source)
                return None  #509 (line in Coconut source)
            if not waiting:  #510 (line in Coconut source)
                return _coconut_tail_call_of(_in_order)(found)  #511 (line in Coconut source)
            token, rest = waiting  #512 (line in Coconut source)
            if not (  #513 (line in Coconut source)
                (isinstance)(token, TokenContent) and (isinstance)(token.content, ContentEntity)):  #514 (line in Coconut source)
                try:  #516 (line in Coconut source)
                    _coconut_tre_check_0 = go is _coconut_recursive_func_1  #516 (line in Coconut source)
                except _coconut.NameError:  #516 (line in Coconut source)
                    _coconut_tre_check_0 = False  #516 (line in Coconut source)
                if _coconut_tre_check_0:  #516 (line in Coconut source)
                    (waiting, size, found,) = (rest, size + len(_render_token(token).encode()), (token, found),)  #516 (line in Coconut source)
                    continue  #516 (line in Coconut source)
                else:  #516 (line in Coconut source)
                    return _coconut_tail_call_of(go)(rest, size + len(_render_token(token).encode()), (token, found))  #516 (line in Coconut source)

            inside = _inside(settings, entities, token.content.name)  #517 (line in Coconut source)
            if inside is None:  #520 (line in Coconut source)
                return None  #518 (line in Coconut source)
            return _coconut_tail_call_of(go)(  #521 (line in Coconut source)
                    reduce(lambda linked, inner: (inner, linked), reversed(inside), rest),  #522 (line in Coconut source)
                    size + 1,  #523 (line in Coconut source)
                    found)  #524 (line in Coconut source)
            return None  #507 (line in Coconut source)

    _coconut_recursive_func_1 = go  #507 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut, "Token": lambda: Token})  #507 (line in Coconut source)


    return _coconut_tail_call_of(go)(reduce(lambda linked, token: (token, linked), reversed(tokens), ()), 0, ())  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #496 (line in Coconut source)


def _inside(settings: ParseSettings, entities: T.Any, name: str) -> _coconut.typing.Optional[T.List[Token]]:  #531 (line in Coconut source)
    if name not in entities:  #532 (line in Coconut source)
        return None  #533 (line in Coconut source)
    try:  #534 (line in Coconut source)
        return [  #535 (line in Coconut source)
            token  #536 (line in Coconut source)
            for _,  #537 (line in Coconut source)
            token in _transduce(_partial(_tokenize, settings), _unread, [entities[name],])]  #538 (line in Coconut source)
    except ParseError:  #540 (line in Coconut source)
        return None  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #531 (line in Coconut source)


_no_events = ({}, ())  #544 (line in Coconut source)


def _eventize(settings: ParseSettings, at: _Step, positioned: T.Any) -> _Step:  #547 (line in Coconut source)
    """Events with where they are, from a token with where it is."""  #548 (line in Coconut source)
    position, token = positioned  #549 (line in Coconut source)
    (entities_before, levels_before), _ = at  #550 (line in Coconut source)
    entities, levels, events = _token_to_events(  #551 (line in Coconut source)
        settings, entities_before, levels_before, token)  #552 (line in Coconut source)
    return ((entities, levels), [(Just(position), event) for event in events])  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eventize)  #547 (line in Coconut source)


_no_text = (_unread, _no_events)  #557 (line in Coconut source)


def _parse_step(settings: ParseSettings, state: T.Any, chunk: _coconut.typing.Optional[str]) -> _Step:  #560 (line in Coconut source)
    """Events with where they are, from text, but without the beginning and the end of the document."""  #561 (line in Coconut source)
    unread, at = state  #562 (line in Coconut source)
# (a byte order mark isn't part of the document)
    text = chunk.removeprefix("\ufeff") if chunk and unread == _unread else chunk  #564 (line in Coconut source)
    new_unread, tokens = _tokenize(settings, unread, text)  #565 (line in Coconut source)
    states = list(scan(_partial(_eventize, settings), tokens, (at, [])))  #566 (line in Coconut source)
    return ((new_unread, states[-1][0]), flatten(map(_coconut.operator.itemgetter((1)), states)))  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_step)  #560 (line in Coconut source)


def _parse_events(settings: ParseSettings, text: str) -> _coconut.typing.Iterable[T.Any]:  #570 (line in Coconut source)
    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [(nothing, EventBeginDocument()),],  #572 (line in Coconut source)
        lambda: _transduce(  #573 (line in Coconut source)
            _partial(_parse_step, settings),  #574 (line in Coconut source)
            _no_text,  #575 (line in Coconut source)
            (text[i:i + 65536] for i in range(0, len(text), 65536))),  #576 (line in Coconut source)
        lambda: [(nothing, EventEndDocument()),]))))  #578 (line in Coconut source)


# The encoding of some bytes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_events)  #570 (line in Coconut source)


_marks = [  #585 (line in Coconut source)
    (b"\0\0\xfe\xff", "utf-32-be"),  #586 (line in Coconut source)
    (b"\xff\xfe\0\0", "utf-32-le"),  #587 (line in Coconut source)
    (b"\xfe\xff", "utf-16-be"),  #588 (line in Coconut source)
    (b"\xff\xfe", "utf-16-le"),  #589 (line in Coconut source)
    (b"\xef\xbb\xbf", "utf-8")]  #590 (line in Coconut source)
_unmarked = {  #592 (line in Coconut source)
    b"\0\0\0<": "utf-32-be",  #593 (line in Coconut source)
    b"<\0\0\0": "utf-32-le",  #594 (line in Coconut source)
    b"\0<\0?": "utf-16-be",  #595 (line in Coconut source)
    b"<\0?\0": "utf-16-le"}  #596 (line in Coconut source)
_declared_encoding = _re.compile(br"""<\?xml[^>]*?\sencoding\s*=\s*["']([\w.:-]+)["']""")  #598 (line in Coconut source)


def _encoding_of(start: bytes) -> (_coconut.typing.Tuple[str, int]):  #601 (line in Coconut source)
    """The name of an encoding, and how many bytes to skip, from how a document starts."""  #602 (line in Coconut source)
    marked = [(name, len(mark)) for mark, name in _marks if start.startswith(mark)]  #603 (line in Coconut source)
    declared = _declared_encoding.match(start)  #604 (line in Coconut source)
    return (  #605 (line in Coconut source)
        marked[0] if marked  #606 (line in Coconut source)
        else (_unmarked[start[:4]], 0) if start[:4] in _unmarked  #607 (line in Coconut source)
        else (_known_encoding(declared[1].decode("ascii", "replace")), 0) if declared  #608 (line in Coconut source)
        else ("utf-8", 0))  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoding_of)  #601 (line in Coconut source)


def _known_encoding(name: str) -> str:  #613 (line in Coconut source)
    try:  #614 (line in Coconut source)
# (bytes that say in ASCII that they're UTF-16 can't be)
        return name if "<".encode(name) == b"<" else "utf-8"  #616 (line in Coconut source)
    except (LookupError, UnicodeError):  #617 (line in Coconut source)
        return "utf-8"  #618 (line in Coconut source)


# Settings for writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known_encoding)  #613 (line in Coconut source)


if TYPE_CHECKING:  #624 (line in Coconut source)
    _AttrOrder = _coconut.TypeAliasType("_AttrOrder", '_coconut.typing.Callable[[Name, T.Mapping[Name, str]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Name, str])]]')  # type: _coconut.typing.TypeAlias  #624 (line in Coconut source)
else:  #624 (line in Coconut source)
    _AttrOrder = _coconut_type_alias('_AttrOrder', '_coconut.typing.Callable[[Name, T.Mapping[Name, str]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Name, str])]]', _coconut.globals())  #624 (line in Coconut source)



def _in_name_order(_: Name, attributes: T.Mapping[Name, str]) -> T.List[(_coconut.typing.Tuple[Name, str])]:  #627 (line in Coconut source)
    return sorted(attributes.items(), key=_coconut.operator.itemgetter((0)))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_name_order)  #627 (line in Coconut source)


class RenderSettings(_coconut.typing.NamedTuple("RenderSettings", [("rsPretty", 'bool'), ("rsNamespaces", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("rsAttrOrder", '_AttrOrder'), ("rsUseCDATA", '_coconut.typing.Callable[[Content], bool]'), ("rsXMLDeclaration", 'bool')])):  #630 (line in Coconut source)
    """
    data RenderSettings = RenderSettings {rsPretty :: Bool, rsNamespaces :: [(Text, Text)], rsAttrOrder :: Name -> Map Name Text -> [(Name, Text)], rsUseCDATA :: Content -> Bool, rsXMLDeclaration :: Bool}
    -- whether to put elements on lines of their own; prefixes and what
    --  namespaces they're for, to declare at the start; what order the
    --  attributes of a Text.XML element go in; what text to write as CDATA;
    --  and whether to start with <?xml ...?>
    """  #643 (line in Coconut source)


# Text from tokens:


# (written as they are, a \r would be read as a newline, and in an attribute, all of these as spaces)
    __slots__ = ()  #630 (line in Coconut source)
    _coconut_is_data = True  #630 (line in Coconut source)
    __match_args__ = ('rsPretty', 'rsNamespaces', 'rsAttrOrder', 'rsUseCDATA', 'rsXMLDeclaration')  #630 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #630 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #630 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #630 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #630 (line in Coconut source)
    def __eq__(self, other):  #630 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #630 (line in Coconut source)
    def __hash__(self):  #630 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #630 (line in Coconut source)
    if not TYPE_CHECKING:  #630 (line in Coconut source)
        rsPretty: bool  #630 (line in Coconut source)
        rsNamespaces: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #630 (line in Coconut source)
        rsAttrOrder: _AttrOrder  #630 (line in Coconut source)
        rsUseCDATA: _coconut.typing.Callable[[Content], bool]  #630 (line in Coconut source)
        rsXMLDeclaration: bool  #630 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #630 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #630 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #630 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #630 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #630 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rsPretty, rsNamespaces, rsAttrOrder, rsUseCDATA, rsXMLDeclaration,) = _coconut.data_field_getters(5)  #630 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #630 (line in Coconut source)
    def __new__(cls,  #630 (line in Coconut source)
        rsPretty: bool=False,  #631 (line in Coconut source)
        rsNamespaces: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=(),  #632 (line in Coconut source)
        rsAttrOrder: _AttrOrder=_in_name_order,  #633 (line in Coconut source)
        rsUseCDATA: _coconut.typing.Callable[[Content], bool]=const(False),  #634 (line in Coconut source)
        rsXMLDeclaration: bool=True):  #635 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rsPretty, rsNamespaces, rsAttrOrder, rsUseCDATA, rsXMLDeclaration))  #630 (line in Coconut source)
    if not TYPE_CHECKING:  #630 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #630 (line in Coconut source)
        _field_defaults = {"rsPretty": __new__.__defaults__[0], "rsNamespaces": __new__.__defaults__[1], "rsAttrOrder": __new__.__defaults__[2], "rsUseCDATA": __new__.__defaults__[3], "rsXMLDeclaration": __new__.__defaults__[4]}  #630 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rsPretty', 'rsNamespaces', 'rsAttrOrder', 'rsUseCDATA', 'rsXMLDeclaration'))  #630 (line in Coconut source)

_text_escapes = str.maketrans({"<": "&lt;", ">": "&gt;", "&": "&amp;", "\r": "&#13;"})  #650 (line in Coconut source)
_attribute_escapes = str.maketrans({  #651 (line in Coconut source)
        "<": "&lt;",  #653 (line in Coconut source)
        "&": "&amp;",  #654 (line in Coconut source)
        '"': "&quot;",  #655 (line in Coconut source)
        "\t": "&#9;",  #656 (line in Coconut source)
        "\n": "&#10;",  #657 (line in Coconut source)
        "\r": "&#13;"})  #658 (line in Coconut source)


def _render_name(name: _TName) -> str:  #663 (line in Coconut source)
    return f"{name[0]}:{name[1]}" if name[0] else name[1]  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_name)  #663 (line in Coconut source)


def _render_attributes(before: str, attributes: _coconut.typing.Iterable[_TAttribute]) -> str:  #666 (line in Coconut source)
    return "".join(  #666 (line in Coconut source)
        (f'{before}{_render_name(name)}="{"".join((_render_content(_attribute_escapes, content) for content in value))}"'  #667 (line in Coconut source)
        for name, value in attributes))  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_attributes)  #666 (line in Coconut source)


if TYPE_CHECKING:  #672 (line in Coconut source)
    @_coconut_tco  #672 (line in Coconut source)
    def _render_content(escapes: T.Any, content: Content) -> str:  #672 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #672 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(ContentText, 1)[0] or ContentText) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentEntity, 1)[0] or ContentEntity):  #672 (line in Coconut source)
                pass  #672 (line in Coconut source)
            else:  #672 (line in Coconut source)
                _coconut.match_must_be_total(content)  #672 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #674 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #675 (line in Coconut source)
        if _coconut.isinstance(content, ContentText):  #674 (line in Coconut source)
            text = _coconut.fields_of(ContentText)(content)[0]  #674 (line in Coconut source)
            return text.translate(escapes)  #674 (line in Coconut source)
        if _coconut.isinstance(content, ContentEntity):  #675 (line in Coconut source)
            name = _coconut.fields_of(ContentEntity)(content)[0]  #675 (line in Coconut source)
            return f"&{name};"  #675 (line in Coconut source)


        raise _coconut.NotImplementedError  #672 (line in Coconut source)
else:  #672 (line in Coconut source)
    @_coconut_tco  #672 (line in Coconut source)
    @_coconut_match_params('2 escapes, content', {"escapes": 'T.Any', "content": 'Content', "return": 'str'})  #673 (line in Coconut source)
    def _render_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #672 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #672 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #672 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #672 (line in Coconut source)
        if not _coconut_match_check_2:  #674 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("escapes" not in _coconut_match_kwargs):  #674 (line in Coconut source)
                _coconut_match_set_name_escapes = _coconut_match_args[0]  #674 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #674 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, ContentText):  #674 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #674 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #674 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_34[0]  #674 (line in Coconut source)
                        if not _coconut_match_kwargs:  #674 (line in Coconut source)
                            _coconut_match_check_2 = True  #674 (line in Coconut source)
            if _coconut_match_check_2:  #674 (line in Coconut source)
                escapes = _coconut_match_set_name_escapes  #674 (line in Coconut source)
                text = _coconut_match_set_name_text  #674 (line in Coconut source)

                return _coconut_tail_call_of(text.translate)(escapes)  #674 (line in Coconut source)

        if not _coconut_match_check_2:  #675 (line in Coconut source)
            if _coconut_match_args_len == 2:  #675 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #675 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, ContentEntity):  #675 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #675 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #675 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_36[0]  #675 (line in Coconut source)
                        if not _coconut_match_kwargs:  #675 (line in Coconut source)
                            _coconut_match_check_2 = True  #675 (line in Coconut source)
            if _coconut_match_check_2:  #675 (line in Coconut source)
                name = _coconut_match_set_name_name  #675 (line in Coconut source)

                return f"&{name};"  #675 (line in Coconut source)



        if _coconut_match_check_2 is False:  #672 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_content:', _coconut_match_args, _coconut_match_kwargs)  #672 (line in Coconut source)




if TYPE_CHECKING:  #678 (line in Coconut source)
    @_coconut_tco  #678 (line in Coconut source)
    def _render_token(token: Token) -> str:  #678 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #678 (line in Coconut source)
            if _coconut.isinstance(token, TokenContent) or _coconut.isinstance(token, TokenBeginElement) or _coconut.isinstance(token, TokenEndElement) or _coconut.isinstance(token, TokenCDATA) or _coconut.isinstance(token, TokenComment) or _coconut.isinstance(token, TokenDoctype) or _coconut.isinstance(token, TokenXMLDeclaration):  #678 (line in Coconut source)
                pass  #678 (line in Coconut source)
            elif _coconut.isinstance(token, TokenInstruction):  #678 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = token[0]  #678 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Instruction, 2)[0] or Instruction):  #678 (line in Coconut source)
                    pass  #678 (line in Coconut source)
                else:  #678 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #678 (line in Coconut source)
            else:  #678 (line in Coconut source)
                _coconut.match_must_be_total(token)  #678 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Instruction, 'Instruction', 2)  # type: _coconut_matched_fields  #691 (line in Coconut source)
        if _coconut.isinstance(token, TokenContent):  #680 (line in Coconut source)
            content = token.content  #680 (line in Coconut source)
            return _render_content(_text_escapes, content)  #680 (line in Coconut source)
        if _coconut.isinstance(token, TokenBeginElement):  #681 (line in Coconut source)
            _coconut_case_name_4 = token.name  #681 (line in Coconut source)
            _coconut_case_attributes_0 = token.attributes  #681 (line in Coconut source)
            closed = token.closed  #681 (line in Coconut source)
            indent = token.indent  #681 (line in Coconut source)
            _coconut_where_unique_0 = list({key: (key, value) for key, value in reversed(_coconut_case_attributes_0)}.values())[::-1] if len(  #684 (line in Coconut source)
                {key for key, _ in _coconut_case_attributes_0}  #685 (line in Coconut source)
                ) < len(_coconut_case_attributes_0) else _coconut_case_attributes_0  #686 (line in Coconut source)
            _coconut_where_before_0 = " " if indent == 0 or len(_coconut_where_unique_0) < 3 else "\n" + " " * indent  #687 (line in Coconut source)
            return f"<{_render_name(_coconut_case_name_4)}{_render_attributes(_coconut_where_before_0, _coconut_where_unique_0)}{'/>' if closed else '>'}"  #682 (line in Coconut source)

        if _coconut.isinstance(token, TokenEndElement):  #688 (line in Coconut source)
            _coconut_case_name_5 = token.name  #688 (line in Coconut source)
            return f"</{_render_name(_coconut_case_name_5)}>"  #688 (line in Coconut source)
        if _coconut.isinstance(token, TokenCDATA):  #689 (line in Coconut source)
            _coconut_case_text_2 = token.text  #689 (line in Coconut source)
            return f"<![CDATA[{_coconut_case_text_2.replace(']]>', ']]]]><![CDATA[>')}]]>"  #689 (line in Coconut source)
        if _coconut.isinstance(token, TokenComment):  #690 (line in Coconut source)
            _coconut_case_text_3 = token.text  #690 (line in Coconut source)
            return f"<!--{_coconut_case_text_3}-->"  #690 (line in Coconut source)
        if _coconut.isinstance(token, TokenInstruction) and _coconut.isinstance(token.instruction, Instruction) and _coconut.bool():  #691 (line in Coconut source)
            target = _coconut.fields_of(Instruction)(token.instruction)[0]  #691 (line in Coconut source)
            _coconut_case_text_4 = _coconut.fields_of(Instruction)(token.instruction)[1]  #691 (line in Coconut source)
            return f"<?{target} {_coconut_case_text_4}?>"  #691 (line in Coconut source)
        if _coconut.isinstance(token, TokenDoctype):  #692 (line in Coconut source)
            _coconut_case_name_6 = token.name  #692 (line in Coconut source)
            external = token.external  #692 (line in Coconut source)
            return (f"<!DOCTYPE {_coconut_case_name_6}{maybe('', _render_external, external)}>")  #693 (line in Coconut source)
        if _coconut.isinstance(token, TokenXMLDeclaration):  #695 (line in Coconut source)
            _coconut_case_attributes_1 = token.attributes  #695 (line in Coconut source)
            return (f"<?xml{_render_attributes(' ', _coconut_case_attributes_1)}?>")  #696 (line in Coconut source)


        raise _coconut.NotImplementedError  #678 (line in Coconut source)
else:  #678 (line in Coconut source)
    @_coconut_tco  #678 (line in Coconut source)
    @_coconut_match_params('1 token', {"token": 'Token', "return": 'str'})  #679 (line in Coconut source)
    def _render_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #678 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #678 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #678 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #678 (line in Coconut source)
        if not _coconut_match_check_3:  #680 (line in Coconut source)
            if _coconut_match_args_len == 1:  #680 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #680 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, TokenContent):  #680 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is TokenContent and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, TokenContent, 'TokenContent', 1)  #680 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #680 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_38[0]  #680 (line in Coconut source)
                        if not _coconut_match_kwargs:  #680 (line in Coconut source)
                            _coconut_match_check_3 = True  #680 (line in Coconut source)
            if _coconut_match_check_3:  #680 (line in Coconut source)
                content = _coconut_match_set_name_content  #680 (line in Coconut source)

                return _coconut_tail_call_of(_render_content)(_text_escapes, content)  #680 (line in Coconut source)

        if not _coconut_match_check_3:  #681 (line in Coconut source)
            if _coconut_match_args_len == 1:  #681 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #681 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, TokenBeginElement):  #681 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is TokenBeginElement and _coconut.len(_coconut_match_temp_39) == 4 else _coconut_match_data_fields(_coconut_match_temp_39, TokenBeginElement, 'TokenBeginElement', 4)  #681 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #681 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_40[0]  #681 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_40[1]  #681 (line in Coconut source)
                        _coconut_match_set_name_closed = _coconut_match_temp_40[2]  #681 (line in Coconut source)
                        _coconut_match_set_name_indent = _coconut_match_temp_40[3]  #681 (line in Coconut source)
                        if not _coconut_match_kwargs:  #681 (line in Coconut source)
                            _coconut_match_check_3 = True  #681 (line in Coconut source)
            if _coconut_match_check_3:  #681 (line in Coconut source)
                name = _coconut_match_set_name_name  #681 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #681 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #681 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #681 (line in Coconut source)

                _coconut_where_unique_0 = list({key: (key, value) for key, value in reversed(attributes)}.values())[::-1] if len(  #684 (line in Coconut source)
                    {key for key, _ in attributes}  #685 (line in Coconut source)
                    ) < len(attributes) else attributes  #686 (line in Coconut source)
                _coconut_where_before_0 = " " if indent == 0 or len(_coconut_where_unique_0) < 3 else "\n" + " " * indent  #687 (line in Coconut source)
                return f"<{_render_name(name)}{_render_attributes(_coconut_where_before_0, _coconut_where_unique_0)}{'/>' if closed else '>'}"  #682 (line in Coconut source)


        if not _coconut_match_check_3:  #688 (line in Coconut source)
            if _coconut_match_args_len == 1:  #688 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #688 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, TokenEndElement):  #688 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is TokenEndElement and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, TokenEndElement, 'TokenEndElement', 1)  #688 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #688 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_42[0]  #688 (line in Coconut source)
                        if not _coconut_match_kwargs:  #688 (line in Coconut source)
                            _coconut_match_check_3 = True  #688 (line in Coconut source)
            if _coconut_match_check_3:  #688 (line in Coconut source)
                name = _coconut_match_set_name_name  #688 (line in Coconut source)

                return f"</{_render_name(name)}>"  #688 (line in Coconut source)

        if not _coconut_match_check_3:  #689 (line in Coconut source)
            if _coconut_match_args_len == 1:  #689 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #689 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, TokenCDATA):  #689 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is TokenCDATA and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, TokenCDATA, 'TokenCDATA', 1)  #689 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #689 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_44[0]  #689 (line in Coconut source)
                        if not _coconut_match_kwargs:  #689 (line in Coconut source)
                            _coconut_match_check_3 = True  #689 (line in Coconut source)
            if _coconut_match_check_3:  #689 (line in Coconut source)
                text = _coconut_match_set_name_text  #689 (line in Coconut source)

                return f"<![CDATA[{text.replace(']]>', ']]]]><![CDATA[>')}]]>"  #689 (line in Coconut source)

        if not _coconut_match_check_3:  #690 (line in Coconut source)
            if _coconut_match_args_len == 1:  #690 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #690 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, TokenComment):  #690 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is TokenComment and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, TokenComment, 'TokenComment', 1)  #690 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #690 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_46[0]  #690 (line in Coconut source)
                        if not _coconut_match_kwargs:  #690 (line in Coconut source)
                            _coconut_match_check_3 = True  #690 (line in Coconut source)
            if _coconut_match_check_3:  #690 (line in Coconut source)
                text = _coconut_match_set_name_text  #690 (line in Coconut source)

                return f"<!--{text}-->"  #690 (line in Coconut source)

        if not _coconut_match_check_3:  #691 (line in Coconut source)
            if _coconut_match_args_len == 1:  #691 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #691 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, TokenInstruction):  #691 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is TokenInstruction and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, TokenInstruction, 'TokenInstruction', 1)  #691 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #691 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[0]  #691 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, Instruction):  #691 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Instruction, 'Instruction', 2)  # type: _coconut_matched_fields  #691 (line in Coconut source)
                            if _coconut_match_temp_50 is not None:  #691 (line in Coconut source)
                                _coconut_match_set_name_target = _coconut_match_temp_50[0]  #691 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_50[1]  #691 (line in Coconut source)
                                if not _coconut_match_kwargs:  #691 (line in Coconut source)
                                    _coconut_match_check_3 = True  #691 (line in Coconut source)
            if _coconut_match_check_3:  #691 (line in Coconut source)
                target = _coconut_match_set_name_target  #691 (line in Coconut source)
                text = _coconut_match_set_name_text  #691 (line in Coconut source)

                return f"<?{target} {text}?>"  #691 (line in Coconut source)

        if not _coconut_match_check_3:  #692 (line in Coconut source)
            if _coconut_match_args_len == 1:  #692 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #692 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, TokenDoctype):  #692 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is TokenDoctype and _coconut.len(_coconut_match_temp_51) == 3 else _coconut_match_data_fields(_coconut_match_temp_51, TokenDoctype, 'TokenDoctype', 3)  #692 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #692 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_52[0]  #692 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_52[1]  #692 (line in Coconut source)
                        if not _coconut_match_kwargs:  #692 (line in Coconut source)
                            _coconut_match_check_3 = True  #692 (line in Coconut source)
            if _coconut_match_check_3:  #692 (line in Coconut source)
                name = _coconut_match_set_name_name  #692 (line in Coconut source)
                external = _coconut_match_set_name_external  #692 (line in Coconut source)

                return (f"<!DOCTYPE {name}{maybe('', _render_external, external)}>")  #693 (line in Coconut source)

        if not _coconut_match_check_3:  #695 (line in Coconut source)
            if _coconut_match_args_len == 1:  #695 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #695 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, TokenXMLDeclaration):  #695 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is TokenXMLDeclaration and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, TokenXMLDeclaration, 'TokenXMLDeclaration', 1)  #695 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #695 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_54[0]  #695 (line in Coconut source)
                        if not _coconut_match_kwargs:  #695 (line in Coconut source)
                            _coconut_match_check_3 = True  #695 (line in Coconut source)
            if _coconut_match_check_3:  #695 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #695 (line in Coconut source)

                return (f"<?xml{_render_attributes(' ', attributes)}?>")  #696 (line in Coconut source)



        if _coconut_match_check_3 is False:  #678 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_token:', _coconut_match_args, _coconut_match_kwargs)  #678 (line in Coconut source)




if TYPE_CHECKING:  #700 (line in Coconut source)
    def _render_external(external: ExternalID) -> str:  #700 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #700 (line in Coconut source)
            if _coconut.isinstance(external, _coconut.unhandled_data_type(SystemID, 1)[0] or SystemID) or _coconut.isinstance(external, _coconut.unhandled_data_type(PublicID, 2)[0] or PublicID):  #700 (line in Coconut source)
                pass  #700 (line in Coconut source)
            else:  #700 (line in Coconut source)
                _coconut.match_must_be_total(external)  #700 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, SystemID, 'SystemID', 1)  # type: _coconut_matched_fields  #702 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, PublicID, 'PublicID', 2)  # type: _coconut_matched_fields  #703 (line in Coconut source)
        if _coconut.isinstance(external, SystemID):  #702 (line in Coconut source)
            _coconut_case_uri_0 = _coconut.fields_of(SystemID)(external)[0]  #702 (line in Coconut source)
            return f' SYSTEM "{_coconut_case_uri_0}"'  #702 (line in Coconut source)
        if _coconut.isinstance(external, PublicID):  #703 (line in Coconut source)
            public = _coconut.fields_of(PublicID)(external)[0]  #703 (line in Coconut source)
            _coconut_case_uri_1 = _coconut.fields_of(PublicID)(external)[1]  #703 (line in Coconut source)
            return f' PUBLIC "{public}" "{_coconut_case_uri_1}"'  #703 (line in Coconut source)


# Tokens from events. The state is the namespaces of the elements that are open, how many there
# are, and an element that's about to begin, because if it ends right away it's written <a/>:


        raise _coconut.NotImplementedError  #700 (line in Coconut source)
else:  #700 (line in Coconut source)
    @_coconut_match_params('1 external', {"external": 'ExternalID', "return": 'str'})  #700 (line in Coconut source)
    def _render_external(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #700 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #700 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #700 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #700 (line in Coconut source)
        if not _coconut_match_check_4:  #702 (line in Coconut source)
            if _coconut_match_args_len == 1:  #702 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #702 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, SystemID):  #702 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, SystemID, 'SystemID', 1)  # type: _coconut_matched_fields  #702 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #702 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_56[0]  #702 (line in Coconut source)
                        if not _coconut_match_kwargs:  #702 (line in Coconut source)
                            _coconut_match_check_4 = True  #702 (line in Coconut source)
            if _coconut_match_check_4:  #702 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #702 (line in Coconut source)

                return f' SYSTEM "{uri}"'  #702 (line in Coconut source)

        if not _coconut_match_check_4:  #703 (line in Coconut source)
            if _coconut_match_args_len == 1:  #703 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #703 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, PublicID):  #703 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, PublicID, 'PublicID', 2)  # type: _coconut_matched_fields  #703 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #703 (line in Coconut source)
                        _coconut_match_set_name_public = _coconut_match_temp_58[0]  #703 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_58[1]  #703 (line in Coconut source)
                        if not _coconut_match_kwargs:  #703 (line in Coconut source)
                            _coconut_match_check_4 = True  #703 (line in Coconut source)
            if _coconut_match_check_4:  #703 (line in Coconut source)
                public = _coconut_match_set_name_public  #703 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #703 (line in Coconut source)

                return f' PUBLIC "{public}" "{uri}"'  #703 (line in Coconut source)







        if _coconut_match_check_4 is False:  #700 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_external:', _coconut_match_args, _coconut_match_kwargs)  #700 (line in Coconut source)




class _Writing(_coconut.typing.NamedTuple("_Writing", [("levels", 'T.Any'), ("depth", 'int'), ("beginning", '_coconut.typing.Optional[EventBeginElement]')])):  #710 (line in Coconut source)
    __slots__ = ()  #710 (line in Coconut source)
    _coconut_is_data = True  #710 (line in Coconut source)
    __match_args__ = ('levels', 'depth', 'beginning')  #710 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #710 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #710 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #710 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #710 (line in Coconut source)
    def __eq__(self, other):  #710 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #710 (line in Coconut source)
    def __hash__(self):  #710 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #710 (line in Coconut source)
    if not TYPE_CHECKING:  #710 (line in Coconut source)
        levels: T.Any  #710 (line in Coconut source)
        depth: int  #710 (line in Coconut source)
        beginning: _coconut.typing.Optional[EventBeginElement]  #710 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #710 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #710 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #710 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #710 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #710 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (levels, depth, beginning,) = _coconut.data_field_getters(3)  #710 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #710 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('levels', 'depth', 'beginning'))  #710 (line in Coconut source)


_no_writing = _Writing((), 0, None)  #713 (line in Coconut source)
_xml_declaration_token = TokenXMLDeclaration([  #714 (line in Coconut source)
    (("", "version"), [ContentText("1.0"),]),  #715 (line in Coconut source)
    (("", "encoding"), [ContentText("UTF-8"),])])  #716 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def _render_event(settings: RenderSettings, state: _Writing, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Writing, T.List[str]]):  #720 (line in Coconut source)
    if state.beginning is None:  #721 (line in Coconut source)
        return _coconut_tail_call_of(_render_next)(settings, state, event)  #722 (line in Coconut source)
    closed = (isinstance)(event, EventEndElement) and event.name == state.beginning.name  #723 (line in Coconut source)
    token, level = _begin_token(settings, state, state.beginning, closed)  #724 (line in Coconut source)
    written = _render_token(token)  #725 (line in Coconut source)
    if closed:  #726 (line in Coconut source)
        return (state._replace(beginning=None), [written,])  #727 (line in Coconut source)
    new_state, following = _render_next(  #728 (line in Coconut source)
        settings, _Writing((level, state.levels), state.depth + 1, None), event)  #729 (line in Coconut source)
    return (new_state, [written, *following])  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_event)  #720 (line in Coconut source)


if TYPE_CHECKING:  #734 (line in Coconut source)
    def _render_next(settings: RenderSettings, state: _Writing, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Writing, T.List[str]]):  #734 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #736 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #741 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #747 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #753 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #754 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #755 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, EventBeginDoctype, 'EventBeginDoctype', 2)  # type: _coconut_matched_fields  #758 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #761 (line in Coconut source)
        if _coconut.isinstance(event, EventBeginElement):  #739 (line in Coconut source)
            _coconut_case_event_0 = event  #740 (line in Coconut source)
            return (state._replace(beginning=_coconut_case_event_0), [])  #740 (line in Coconut source)
        if _coconut.isinstance(event, EventContent):  #741 (line in Coconut source)
            content = _coconut.fields_of(EventContent)(event)[0]  #741 (line in Coconut source)
            _coconut_where_token_0 = (  #742 (line in Coconut source)
                TokenCDATA(content[0])  #743 (line in Coconut source)
                if settings.rsUseCDATA(content)  #744 (line in Coconut source)
                else TokenContent(content))  #745 (line in Coconut source)
            return (state, [_render_token(_coconut_where_token_0),])  #741 (line in Coconut source)

        if _coconut.isinstance(event, EventEndElement):  #747 (line in Coconut source)
            _coconut_case_name_7 = _coconut.fields_of(EventEndElement)(event)[0]  #747 (line in Coconut source)
            level, outer = state.levels or (_top, ())  #748 (line in Coconut source)
            return (  #749 (line in Coconut source)
                _Writing(outer, state.depth - 1, None),  #750 (line in Coconut source)
                [_render_token(TokenEndElement(_from_name(level, _coconut_case_name_7))),])  #751 (line in Coconut source)
        if _coconut.isinstance(event, EventComment):  #753 (line in Coconut source)
            _coconut_case_text_5 = _coconut.fields_of(EventComment)(event)[0]  #753 (line in Coconut source)
            return (state, [_render_token(TokenComment(_coconut_case_text_5)),])  #753 (line in Coconut source)
        if _coconut.isinstance(event, EventCDATA):  #754 (line in Coconut source)
            _coconut_case_text_6 = _coconut.fields_of(EventCDATA)(event)[0]  #754 (line in Coconut source)
            return (state, [_render_token(TokenCDATA(_coconut_case_text_6)),])  #754 (line in Coconut source)
        if _coconut.isinstance(event, EventInstruction):  #755 (line in Coconut source)
            instruction = _coconut.fields_of(EventInstruction)(event)[0]  #755 (line in Coconut source)
            return (state, [_render_token(TokenInstruction(instruction)),])  #756 (line in Coconut source)
        if _coconut.isinstance(event, EventBeginDoctype):  #758 (line in Coconut source)
            _coconut_case_name_8 = _coconut.fields_of(EventBeginDoctype)(event)[0]  #758 (line in Coconut source)
            external = _coconut.fields_of(EventBeginDoctype)(event)[1]  #758 (line in Coconut source)
            return (state, [_render_token(TokenDoctype(_coconut_case_name_8, external, [])),])  #759 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(EventBeginDocument, _coconut.typing.cast(EventBeginDocument, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #761 (line in Coconut source)
        if _coconut.is_instance(event, _coconut_case_instance_0):  #761 (line in Coconut source)
            return (  #762 (line in Coconut source)
                state,  #763 (line in Coconut source)
                [_render_token(_xml_declaration_token),] if settings.rsXMLDeclaration else [])  #764 (line in Coconut source)
        return (state, [])  #766 (line in Coconut source)


# (here, a level's prefixes are from namespaces to prefixes)


else:  #734 (line in Coconut source)
    @_coconut_match_params('0 settings, state, event', {"settings": 'RenderSettings', "state": '_Writing', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Writing, T.List[str]])'})  #734 (line in Coconut source)
    def _render_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #734 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #734 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #734 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #734 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #734 (line in Coconut source)
        if not _coconut_match_check_5:  #736 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #736 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("event" in _coconut_match_kwargs)):  #736 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #736 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("event")  #736 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, EventBeginElement):  #736 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_59  #736 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_60  #736 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #736 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #736 (line in Coconut source)
                        if not _coconut_match_kwargs:  #736 (line in Coconut source)
                            _coconut_match_check_5 = True  #736 (line in Coconut source)
            if _coconut_match_check_5:  #736 (line in Coconut source)
                state = _coconut_match_set_name_state  #736 (line in Coconut source)
                event = _coconut_match_set_name_event  #736 (line in Coconut source)

                return (state._replace(beginning=event), [])  #740 (line in Coconut source)

        if not _coconut_match_check_5:  #741 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #741 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #741 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #741 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #741 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2]  #741 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, EventContent):  #741 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #741 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #741 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_63[0]  #741 (line in Coconut source)
                        if not _coconut_match_kwargs:  #741 (line in Coconut source)
                            _coconut_match_check_5 = True  #741 (line in Coconut source)
            if _coconut_match_check_5:  #741 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #741 (line in Coconut source)
                state = _coconut_match_set_name_state  #741 (line in Coconut source)
                content = _coconut_match_set_name_content  #741 (line in Coconut source)

                _coconut_where_token_0 = (TokenCDATA(content[0])  #743 (line in Coconut source)
                    if settings.rsUseCDATA(content)  #744 (line in Coconut source)
                    else TokenContent(content))  #745 (line in Coconut source)
                return (state, [_render_token(_coconut_where_token_0),])  #741 (line in Coconut source)


        if not _coconut_match_check_5:  #747 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #747 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #747 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #747 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2]  #747 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, EventEndElement):  #747 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #747 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #747 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_65[0]  #747 (line in Coconut source)
                        if not _coconut_match_kwargs:  #747 (line in Coconut source)
                            _coconut_match_check_5 = True  #747 (line in Coconut source)
            if _coconut_match_check_5:  #747 (line in Coconut source)
                state = _coconut_match_set_name_state  #747 (line in Coconut source)
                name = _coconut_match_set_name_name  #747 (line in Coconut source)

                level, outer = state.levels or (_top, ())  #748 (line in Coconut source)
                return (_Writing(outer, state.depth - 1, None),  #750 (line in Coconut source)
                    [_render_token(TokenEndElement(_from_name(level, name))),])  #751 (line in Coconut source)

        if not _coconut_match_check_5:  #753 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #753 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #753 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #753 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2]  #753 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, EventComment):  #753 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #753 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #753 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_67[0]  #753 (line in Coconut source)
                        if not _coconut_match_kwargs:  #753 (line in Coconut source)
                            _coconut_match_check_5 = True  #753 (line in Coconut source)
            if _coconut_match_check_5:  #753 (line in Coconut source)
                state = _coconut_match_set_name_state  #753 (line in Coconut source)
                text = _coconut_match_set_name_text  #753 (line in Coconut source)

                return (state, [_render_token(TokenComment(text)),])  #753 (line in Coconut source)

        if not _coconut_match_check_5:  #754 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #754 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #754 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #754 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2]  #754 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, EventCDATA):  #754 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #754 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #754 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_69[0]  #754 (line in Coconut source)
                        if not _coconut_match_kwargs:  #754 (line in Coconut source)
                            _coconut_match_check_5 = True  #754 (line in Coconut source)
            if _coconut_match_check_5:  #754 (line in Coconut source)
                state = _coconut_match_set_name_state  #754 (line in Coconut source)
                text = _coconut_match_set_name_text  #754 (line in Coconut source)

                return (state, [_render_token(TokenCDATA(text)),])  #754 (line in Coconut source)

        if not _coconut_match_check_5:  #755 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #755 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #755 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #755 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[2]  #755 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, EventInstruction):  #755 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #755 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #755 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_71[0]  #755 (line in Coconut source)
                        if not _coconut_match_kwargs:  #755 (line in Coconut source)
                            _coconut_match_check_5 = True  #755 (line in Coconut source)
            if _coconut_match_check_5:  #755 (line in Coconut source)
                state = _coconut_match_set_name_state  #755 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #755 (line in Coconut source)

                return (state, [_render_token(TokenInstruction(instruction)),])  #756 (line in Coconut source)

        if not _coconut_match_check_5:  #758 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #758 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #758 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #758 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2]  #758 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, EventBeginDoctype):  #758 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, EventBeginDoctype, 'EventBeginDoctype', 2)  # type: _coconut_matched_fields  #758 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #758 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_73[0]  #758 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_73[1]  #758 (line in Coconut source)
                        if not _coconut_match_kwargs:  #758 (line in Coconut source)
                            _coconut_match_check_5 = True  #758 (line in Coconut source)
            if _coconut_match_check_5:  #758 (line in Coconut source)
                state = _coconut_match_set_name_state  #758 (line in Coconut source)
                name = _coconut_match_set_name_name  #758 (line in Coconut source)
                external = _coconut_match_set_name_external  #758 (line in Coconut source)

                return (state, [_render_token(TokenDoctype(name, external, [])),])  #759 (line in Coconut source)

        if not _coconut_match_check_5:  #761 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #761 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #761 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #761 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #761 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2]  #761 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, EventBeginDocument):  #761 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #761 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #761 (line in Coconut source)
                        if not _coconut_match_kwargs:  #761 (line in Coconut source)
                            _coconut_match_check_5 = True  #761 (line in Coconut source)
            if _coconut_match_check_5:  #761 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #761 (line in Coconut source)
                state = _coconut_match_set_name_state  #761 (line in Coconut source)

                return (state,  #763 (line in Coconut source)
                    [_render_token(_xml_declaration_token),] if settings.rsXMLDeclaration else [])  #764 (line in Coconut source)

        if not _coconut_match_check_5:  #766 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #766 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #766 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #766 (line in Coconut source)
                if not _coconut_match_kwargs:  #766 (line in Coconut source)
                    _coconut_match_check_5 = True  #766 (line in Coconut source)
            if _coconut_match_check_5:  #766 (line in Coconut source)
                state = _coconut_match_set_name_state  #766 (line in Coconut source)

                return (state, [])  #766 (line in Coconut source)






        if _coconut_match_check_5 is False:  #734 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_next:', _coconut_match_args, _coconut_match_kwargs)  #734 (line in Coconut source)




def _from_name(level: _Level, name: Name) -> _TName:  #772 (line in Coconut source)
    """How to write the name of an element whose namespace has been declared."""  #773 (line in Coconut source)
    local, namespace = name.nameLocalName, name.nameNamespace  #774 (line in Coconut source)
    if namespace == Just(_XML_NAMESPACE):  #775 (line in Coconut source)
        return ("xml", local)  #776 (line in Coconut source)
    if (isinstance)(namespace, Just) and namespace != level.default:  #777 (line in Coconut source)
        return (level.prefixes[namespace.x], local)  #778 (line in Coconut source)
    return ("", local)  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_name)  #772 (line in Coconut source)


def _begin_token(settings: RenderSettings, state: _Writing, event: EventBeginElement, closed: bool) -> (_coconut.typing.Tuple[Token, _Level]):  #782 (line in Coconut source)
    outer = state.levels[0] if state.levels else _top  #783 (line in Coconut source)
    own_level, name, own = _begin_name(outer, event.name)  #784 (line in Coconut source)
    unique = list(  #785 (line in Coconut source)
        {key: (key, value) for key, value in reversed(event.attributes)}.items())  #786 (line in Coconut source)
    level, attributes = reduce(  #788 (line in Coconut source)
        _add_attribute, [attribute for _, attribute in unique], (own_level, own))  #789 (line in Coconut source)
    present = {key for key, _ in attributes}  #791 (line in Coconut source)
# (the settings' namespaces are declared by the root)
    added = [] if state.levels else [  #793 (line in Coconut source)
        (prefix, uri)  #794 (line in Coconut source)
        for prefix, uri in settings.rsNamespaces  #795 (line in Coconut source)
        if ("xmlns", prefix) not in present]  #796 (line in Coconut source)
    declared: T.List[_TAttribute] = [  #798 (line in Coconut source)
        (("xmlns", prefix), [ContentText(uri),]) for prefix, uri in added]  #799 (line in Coconut source)
    return (  #801 (line in Coconut source)
        TokenBeginElement(  #802 (line in Coconut source)
            name,  #803 (line in Coconut source)
            declared + attributes,  #804 (line in Coconut source)
            closed,  #805 (line in Coconut source)
            2 + 4 * state.depth if settings.rsPretty else 0),  #806 (line in Coconut source)
        level._replace(  #808 (line in Coconut source)
            prefixes={**{uri: prefix for prefix, uri in added}, **level.prefixes}  #809 (line in Coconut source)
        ) if added else level)  #810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin_token)  #782 (line in Coconut source)


def _begin_name(level: _Level, name: Name) -> (_coconut.typing.Tuple[_Level, _TName, T.List[_TAttribute]]):  #814 (line in Coconut source)
    """How to write an element's name, and what that has to declare."""  #815 (line in Coconut source)
    local, namespace, prefix = name.nameLocalName, name.nameNamespace, name.namePrefix  #816 (line in Coconut source)
    if namespace == Just(_XML_NAMESPACE):  #817 (line in Coconut source)
        return (level, ("xml", local), [])  #818 (line in Coconut source)
    if namespace == level.default:  #819 (line in Coconut source)
        return (level, ("", local), [])  #820 (line in Coconut source)
    if not (isinstance)(namespace, Just):  #821 (line in Coconut source)
        return (level._replace(default=nothing), ("", local), [(("", "xmlns"), []),])  #822 (line in Coconut source)
    uri = namespace.x  #823 (line in Coconut source)
    if not (isinstance)(prefix, Just):  #824 (line in Coconut source)
        return (  #825 (line in Coconut source)
            level._replace(default=namespace),  #826 (line in Coconut source)
            ("", local),  #827 (line in Coconut source)
            [(("", "xmlns"), [ContentText(uri),]),])  #828 (line in Coconut source)
    if level.prefixes.get(uri) == prefix.x:  #830 (line in Coconut source)
        return (level, (prefix.x, local), [])  #831 (line in Coconut source)
    return (  #832 (line in Coconut source)
        level._replace(prefixes={**level.prefixes, uri: prefix.x}),  #833 (line in Coconut source)
        (prefix.x, local),  #834 (line in Coconut source)
        [(("xmlns", prefix.x), [ContentText(uri),]),])  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin_name)  #814 (line in Coconut source)


def _add_attribute(  #839 (line in Coconut source)
    at: (_coconut.typing.Tuple[_Level, T.List[_TAttribute]]), attribute: (_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])) -> (  #840 (line in Coconut source)
    _coconut.typing.Tuple[_Level, T.List[_TAttribute]]):  #841 (line in Coconut source)
    """Puts an attribute before the others, and what it has to declare before that."""  #842 (line in Coconut source)
    (level, attributes), (name, value) = at, attribute  #843 (line in Coconut source)
    if not (isinstance)(name.nameNamespace, Just):  #844 (line in Coconut source)
        return (level, [(_split_name(name.nameLocalName), list(value)), *attributes])  #845 (line in Coconut source)
    uri = name.nameNamespace.x  #846 (line in Coconut source)
    if uri == _XML_NAMESPACE:  #847 (line in Coconut source)
        return (level, [(("xml", name.nameLocalName), list(value)), *attributes])  #848 (line in Coconut source)
    if uri in level.prefixes:  #849 (line in Coconut source)
        return (  #850 (line in Coconut source)
            level,  #851 (line in Coconut source)
            [((level.prefixes[uri], name.nameLocalName), list(value)), *attributes])  #852 (line in Coconut source)
    prefix = _unused(maybe("ns", ident, name.namePrefix), set(level.prefixes.values()))  #854 (line in Coconut source)
    return (  #855 (line in Coconut source)
        level._replace(prefixes={**level.prefixes, uri: prefix}), [  #856 (line in Coconut source)
            (("xmlns", prefix), [ContentText(uri),]),  #858 (line in Coconut source)
            ((prefix, name.nameLocalName), list(value)),  #859 (line in Coconut source)
            *attributes])  #860 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_attribute)  #839 (line in Coconut source)


@_coconut_tco  #865 (line in Coconut source)
def _unused(prefix: str, used: T.Set[str]) -> str:  #865 (line in Coconut source)
    while True:  #865 (line in Coconut source)
        if prefix in used:  #866 (line in Coconut source)
            try:  #866 (line in Coconut source)
                _coconut_tre_check_0 = _unused is _coconut_recursive_func_2  #866 (line in Coconut source)
            except _coconut.NameError:  #866 (line in Coconut source)
                _coconut_tre_check_0 = False  #866 (line in Coconut source)
            if _coconut_tre_check_0:  #866 (line in Coconut source)
                (prefix, used,) = (prefix + "_", used,)  #866 (line in Coconut source)
                continue  #866 (line in Coconut source)
            else:  #866 (line in Coconut source)
                return _coconut_tail_call_of(_unused)(prefix + "_", used)  #866 (line in Coconut source)
        return prefix  #866 (line in Coconut source)
        return None  #865 (line in Coconut source)






_coconut_recursive_func_2 = _unused  #865 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unused)  #865 (line in Coconut source)


class _Layout(_coconut.typing.NamedTuple("_Layout", [("level", 'int'), ("beginning", '_coconut.typing.Optional[EventBeginElement]'), ("contents", 'T.Tuple[Content, ...]')])):  #874 (line in Coconut source)
    __slots__ = ()  #874 (line in Coconut source)
    _coconut_is_data = True  #874 (line in Coconut source)
    __match_args__ = ('level', 'beginning', 'contents')  #874 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #874 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #874 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #874 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #874 (line in Coconut source)
    def __eq__(self, other):  #874 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #874 (line in Coconut source)
    def __hash__(self):  #874 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #874 (line in Coconut source)
    if not TYPE_CHECKING:  #874 (line in Coconut source)
        level: int  #874 (line in Coconut source)
        beginning: _coconut.typing.Optional[EventBeginElement]  #874 (line in Coconut source)
        contents: T.Tuple[Content, ...]  #874 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #874 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #874 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #874 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #874 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #874 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, beginning, contents,) = _coconut.data_field_getters(3)  #874 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #874 (line in Coconut source)
    def __new__(cls,  #874 (line in Coconut source)
        level: int,  #875 (line in Coconut source)
        beginning: _coconut.typing.Optional[EventBeginElement]=None,  #876 (line in Coconut source)
        contents: T.Tuple[Content, ...]=()):  #877 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (level, beginning, contents))  #874 (line in Coconut source)
    if not TYPE_CHECKING:  #874 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #874 (line in Coconut source)
        _field_defaults = {"beginning": __new__.__defaults__[0], "contents": __new__.__defaults__[1]}  #874 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'beginning', 'contents'))  #874 (line in Coconut source)


_no_layout = _Layout(0)  #881 (line in Coconut source)
_newline = EventContent(ContentText("\n"))  #882 (line in Coconut source)


def _indented(level: int, events: _coconut.typing.Sequence[Event]) -> T.List[Event]:  #885 (line in Coconut source)
    return [EventContent(ContentText("    " * level)), *events, _newline]  #886 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #885 (line in Coconut source)


def _words(text: str) -> str:  #890 (line in Coconut source)
    return " ".join(text.split())  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #890 (line in Coconut source)


if TYPE_CHECKING:  #893 (line in Coconut source)
    def _tidied(content: Content) -> T.List[Event]:  #893 (line in Coconut source)
        """Text with its spaces and newlines each as one space, unless there's nothing else."""  #893 (line in Coconut source)

        _coconut_case_fields_15 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #896 (line in Coconut source)
        if _coconut.isinstance(content, ContentText):  #897 (line in Coconut source)
            text = _coconut.fields_of(ContentText)(content)[0]  #897 (line in Coconut source)
            return [EventContent(ContentText(words)) for words in [_words(text),] if words]  #897 (line in Coconut source)
        return [EventContent(content),]  #899 (line in Coconut source)


else:  #893 (line in Coconut source)
    @_coconut_match_params('0 content', {"content": 'Content', "return": 'T.List[Event]'})  #893 (line in Coconut source)
    def _tidied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #893 (line in Coconut source)
        """Text with its spaces and newlines each as one space, unless there's nothing else."""  #893 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #893 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #893 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #893 (line in Coconut source)
        if not _coconut_match_check_6:  #896 (line in Coconut source)
            if _coconut_match_args_len == 1:  #896 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #896 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, ContentText):  #896 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #896 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #896 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_77[0]  #896 (line in Coconut source)
                        if not _coconut_match_kwargs:  #896 (line in Coconut source)
                            _coconut_match_check_6 = True  #896 (line in Coconut source)
            if _coconut_match_check_6:  #896 (line in Coconut source)
                text = _coconut_match_set_name_text  #896 (line in Coconut source)

                return [EventContent(ContentText(words)) for words in [_words(text),] if words]  #897 (line in Coconut source)

        if not _coconut_match_check_6:  #899 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("content" in _coconut_match_kwargs)):  #899 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("content")  #899 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_78  #899 (line in Coconut source)
                if not _coconut_match_kwargs:  #899 (line in Coconut source)
                    _coconut_match_check_6 = True  #899 (line in Coconut source)
            if _coconut_match_check_6:  #899 (line in Coconut source)
                content = _coconut_match_set_name_content  #899 (line in Coconut source)

                return [EventContent(content),]  #899 (line in Coconut source)



        if _coconut_match_check_6 is False:  #893 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tidied:', _coconut_match_args, _coconut_match_kwargs)  #893 (line in Coconut source)




if TYPE_CHECKING:  #902 (line in Coconut source)
    @_coconut_tco  #902 (line in Coconut source)
    def _prettify(state: _Layout, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Layout, T.List[Event]]):  #902 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #902 (line in Coconut source)
            if _coconut.isinstance(state, _Layout):  #902 (line in Coconut source)
                pass  #902 (line in Coconut source)
            else:  #902 (line in Coconut source)
                _coconut.match_must_be_total(state)  #902 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #904 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #907 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #913 (line in Coconut source)
        if _coconut.isinstance(event, EventContent):  #904 (line in Coconut source)
            _coconut_case_content_0 = _coconut.fields_of(EventContent)(event)[0]  #904 (line in Coconut source)
            if state.beginning is None:  #904 (line in Coconut source)
                return (state._replace(contents=(*state.contents, _coconut_case_content_0)), [])  #905 (line in Coconut source)
        if _coconut.isinstance(event, EventCDATA):  #907 (line in Coconut source)
            text = _coconut.fields_of(EventCDATA)(event)[0]  #907 (line in Coconut source)
            if state.beginning is None:  #907 (line in Coconut source)
                return (state._replace(contents=(*state.contents, ContentText(text))), [])  #908 (line in Coconut source)
        _coconut_case_event_1 = _coconut_sentinel  #909 (line in Coconut source)
        if state.contents:  #909 (line in Coconut source)
            _coconut_where_tidied_0 = [tidy for content in state.contents for tidy in _tidied(content)]  #910 (line in Coconut source)
            _coconut_where_new_state_0, _coconut_where_events_0 = _prettify_next(state.level, _coconut_case_event_1)  #911 (line in Coconut source)
            return (_coconut_where_new_state_0, [*(_indented(state.level, _coconut_where_tidied_0) if _coconut_where_tidied_0 else []), *_coconut_where_events_0])  #909 (line in Coconut source)

        if _coconut.isinstance(state, _Layout) and state.beginning is None and _coconut.bool():  #912 (line in Coconut source)
            _coconut_case_level_2 = state.level  #912 (line in Coconut source)
            return _prettify_next(_coconut_case_level_2, event)  #912 (line in Coconut source)
        if _coconut.isinstance(state, _Layout) and _coconut.isinstance(event, EventEndElement):  #913 (line in Coconut source)
            _coconut_case_beginning_0 = _coconut_sentinel  #913 (line in Coconut source)
            _coconut_case_level_3 = state.level  #913 (line in Coconut source)
            _coconut_case_event_2 = event  #913 (line in Coconut source)
            return (_Layout(_coconut_case_level_3), _indented(_coconut_case_level_3, [_coconut_case_beginning_0, _coconut_case_event_2]))  #914 (line in Coconut source)
        if _coconut.isinstance(state, _Layout):  #915 (line in Coconut source)
            _coconut_case_beginning_1 = _coconut_case_event_3 = _coconut_sentinel  #915 (line in Coconut source)
            _coconut_case_level_4 = state.level  #915 (line in Coconut source)
            _coconut_where_new_state_1, _coconut_where_events_1 = _prettify(_Layout(_coconut_case_level_4 + 1), _coconut_case_event_3)  #916 (line in Coconut source)


            return (_coconut_where_new_state_1, [*_indented(_coconut_case_level_4, [_coconut_case_beginning_1,]), *_coconut_where_events_1])  #915 (line in Coconut source)

        raise _coconut.NotImplementedError  #902 (line in Coconut source)
else:  #902 (line in Coconut source)
    @_coconut_tco  #902 (line in Coconut source)
    @_coconut_match_params('0 state, event', {"state": '_Layout', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Layout, T.List[Event]])'})  #903 (line in Coconut source)
    def _prettify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #902 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #902 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #902 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #902 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #902 (line in Coconut source)
        if not _coconut_match_check_7:  #904 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #904 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #904 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1]  #904 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, EventContent):  #904 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #904 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #904 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_80[0]  #904 (line in Coconut source)
                        if not _coconut_match_kwargs:  #904 (line in Coconut source)
                            _coconut_match_check_7 = True  #904 (line in Coconut source)
            if _coconut_match_check_7:  #904 (line in Coconut source)
                state = _coconut_match_set_name_state  #904 (line in Coconut source)
                content = _coconut_match_set_name_content  #904 (line in Coconut source)
                if state.beginning is None:  #904 (line in Coconut source)

                    return (state._replace(contents=(*state.contents, content)), [])  #905 (line in Coconut source)
                else:  #904 (line in Coconut source)
                    _coconut_match_check_7 = False  #904 (line in Coconut source)

        if not _coconut_match_check_7:  #907 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #907 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #907 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[1]  #907 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, EventCDATA):  #907 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #907 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #907 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_82[0]  #907 (line in Coconut source)
                        if not _coconut_match_kwargs:  #907 (line in Coconut source)
                            _coconut_match_check_7 = True  #907 (line in Coconut source)
            if _coconut_match_check_7:  #907 (line in Coconut source)
                state = _coconut_match_set_name_state  #907 (line in Coconut source)
                text = _coconut_match_set_name_text  #907 (line in Coconut source)
                if state.beginning is None:  #907 (line in Coconut source)

                    return (state._replace(contents=(*state.contents, ContentText(text))), [])  #908 (line in Coconut source)
                else:  #907 (line in Coconut source)
                    _coconut_match_check_7 = False  #907 (line in Coconut source)

        if not _coconut_match_check_7:  #909 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #909 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #909 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #909 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #909 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_83  #909 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_84  #909 (line in Coconut source)
                if not _coconut_match_kwargs:  #909 (line in Coconut source)
                    _coconut_match_check_7 = True  #909 (line in Coconut source)
            if _coconut_match_check_7:  #909 (line in Coconut source)
                state = _coconut_match_set_name_state  #909 (line in Coconut source)
                event = _coconut_match_set_name_event  #909 (line in Coconut source)
                if state.contents:  #909 (line in Coconut source)

                    _coconut_where_tidied_0 = [tidy for content in state.contents for tidy in _tidied(content)]  #910 (line in Coconut source)
                    _coconut_where_new_state_0, _coconut_where_events_0 = _prettify_next(state.level, event)  #911 (line in Coconut source)
                    return (_coconut_where_new_state_0, [*(_indented(state.level, _coconut_where_tidied_0) if _coconut_where_tidied_0 else []), *_coconut_where_events_0])  #909 (line in Coconut source)

                else:  #909 (line in Coconut source)
                    _coconut_match_check_7 = False  #909 (line in Coconut source)

        if not _coconut_match_check_7:  #912 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #912 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #912 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0]  #912 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #912 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, _Layout):  #912 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_temp_85 if _coconut_type(_coconut_match_temp_85) is _Layout and _coconut.len(_coconut_match_temp_85) == 3 else _coconut_match_data_fields(_coconut_match_temp_85, _Layout, '_Layout', 3)  #912 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_86  #912 (line in Coconut source)
                    if (_coconut_match_temp_87 is not None) and (_coconut_match_temp_87[1] is None):  #912 (line in Coconut source)
                        _coconut_match_set_name_level = _coconut_match_temp_87[0]  #912 (line in Coconut source)
                        if not _coconut_match_kwargs:  #912 (line in Coconut source)
                            _coconut_match_check_7 = True  #912 (line in Coconut source)
            if _coconut_match_check_7:  #912 (line in Coconut source)
                level = _coconut_match_set_name_level  #912 (line in Coconut source)
                event = _coconut_match_set_name_event  #912 (line in Coconut source)

                return _coconut_tail_call_of(_prettify_next)(level, event)  #912 (line in Coconut source)

        if not _coconut_match_check_7:  #913 (line in Coconut source)
            if not TYPE_CHECKING:  #913 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], _Layout)) if 1 <= _coconut_match_args_len <= 2 else False  #913 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #913 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #913 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #913 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[0]  #913 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #913 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_88, _Layout)) and (_coconut.isinstance(_coconut_match_temp_89, EventEndElement)):  #913 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is _Layout and _coconut.len(_coconut_match_temp_88) == 3 else _coconut_match_data_fields(_coconut_match_temp_88, _Layout, '_Layout', 3)  #913 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_89  #913 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_89, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #913 (line in Coconut source)
                        if (_coconut_match_temp_90 is not None) and (_coconut_match_temp_91 is not None):  #913 (line in Coconut source)
                            _coconut_match_set_name_level = _coconut_match_temp_90[0]  #913 (line in Coconut source)
                            _coconut_match_set_name_beginning = _coconut_match_temp_90[1]  #913 (line in Coconut source)
                            if not _coconut_match_kwargs:  #913 (line in Coconut source)
                                _coconut_match_check_7 = True  #913 (line in Coconut source)
                if _coconut_match_check_7:  #913 (line in Coconut source)
                    level = _coconut_match_set_name_level  #913 (line in Coconut source)
                    beginning = _coconut_match_set_name_beginning  #913 (line in Coconut source)
                    event = _coconut_match_set_name_event  #913 (line in Coconut source)

                    return (_Layout(level), _indented(level, [beginning, event]))  #914 (line in Coconut source)

        if not _coconut_match_check_7:  #915 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #915 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #915 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #915 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0]  #915 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #915 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_92, _Layout):  #915 (line in Coconut source)
                        _coconut_match_temp_94 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is _Layout and _coconut.len(_coconut_match_temp_92) == 3 else _coconut_match_data_fields(_coconut_match_temp_92, _Layout, '_Layout', 3)  #915 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_93  #915 (line in Coconut source)
                        if _coconut_match_temp_94 is not None:  #915 (line in Coconut source)
                            _coconut_match_set_name_level = _coconut_match_temp_94[0]  #915 (line in Coconut source)
                            _coconut_match_set_name_beginning = _coconut_match_temp_94[1]  #915 (line in Coconut source)
                            if not _coconut_match_kwargs:  #915 (line in Coconut source)
                                _coconut_match_check_7 = True  #915 (line in Coconut source)
                if _coconut_match_check_7:  #915 (line in Coconut source)
                    level = _coconut_match_set_name_level  #915 (line in Coconut source)
                    beginning = _coconut_match_set_name_beginning  #915 (line in Coconut source)
                    event = _coconut_match_set_name_event  #915 (line in Coconut source)

                    _coconut_where_new_state_1, _coconut_where_events_1 = _prettify(_Layout(level + 1), event)  #916 (line in Coconut source)


                    return (_coconut_where_new_state_1, [*_indented(level, [beginning,]), *_coconut_where_events_1])  #915 (line in Coconut source)


        if _coconut_match_check_7 is False:  #902 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prettify:', _coconut_match_args, _coconut_match_kwargs)  #902 (line in Coconut source)




if TYPE_CHECKING:  #919 (line in Coconut source)
    def _prettify_next(level: int, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Layout, T.List[Event]]):  #919 (line in Coconut source)

        _coconut_case_fields_19 = _coconut_match_fields(None, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #921 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #922 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #924 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #927 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #930 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, EventEndDoctype, 'EventEndDoctype', 0)  # type: _coconut_matched_fields  #930 (line in Coconut source)
        if _coconut.isinstance(event, EventBeginElement):  #921 (line in Coconut source)
            _coconut_case_event_4 = event  #921 (line in Coconut source)
            return (_Layout(level, _coconut_case_event_4), [])  #921 (line in Coconut source)
        if _coconut.isinstance(event, EventEndElement):  #922 (line in Coconut source)
            _coconut_case_event_5 = event  #922 (line in Coconut source)
            _coconut_where_outer_0 = max(0, level - 1)  #923 (line in Coconut source)
            return (_Layout(_coconut_where_outer_0), _indented(_coconut_where_outer_0, [_coconut_case_event_5,]))  #922 (line in Coconut source)

        if _coconut.isinstance(event, EventInstruction):  #924 (line in Coconut source)
            _coconut_case_event_6 = event  #925 (line in Coconut source)
            return (_Layout(level), _indented(level, [_coconut_case_event_6,]))  #925 (line in Coconut source)
        if _coconut.isinstance(event, EventComment):  #927 (line in Coconut source)
            text = _coconut.fields_of(EventComment)(event)[0]  #927 (line in Coconut source)
            return (_Layout(level), _indented(level, [EventComment(f" {_words(text)} "),]))  #928 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(EventBeginDocument, _coconut.typing.cast(EventBeginDocument, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #930 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(EventEndDoctype, _coconut.typing.cast(EventEndDoctype, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #930 (line in Coconut source)
        if (_coconut.is_instance(event, _coconut_case_instance_1) or  #932 (line in Coconut source)
            _coconut.is_instance(event, _coconut_case_instance_2)):  #933 (line in Coconut source)
            _coconut_case_event_7 = event  #933 (line in Coconut source)
            return (_Layout(level), [_coconut_case_event_7, _newline])  #933 (line in Coconut source)
        if event is None:  #934 (line in Coconut source)
            return (_Layout(level), [])  #934 (line in Coconut source)
        return (_Layout(level), [event,])  #935 (line in Coconut source)


else:  #919 (line in Coconut source)
    @_coconut_match_params('0 level, event', {"level": 'int', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Layout, T.List[Event]])'})  #919 (line in Coconut source)
    def _prettify_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #919 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #919 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #919 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #919 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #919 (line in Coconut source)
        if not _coconut_match_check_8:  #921 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #921 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #921 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #921 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #921 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, EventBeginElement):  #921 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_95  #921 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_96  #921 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_fields(_coconut_match_temp_96, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #921 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #921 (line in Coconut source)
                        if not _coconut_match_kwargs:  #921 (line in Coconut source)
                            _coconut_match_check_8 = True  #921 (line in Coconut source)
            if _coconut_match_check_8:  #921 (line in Coconut source)
                level = _coconut_match_set_name_level  #921 (line in Coconut source)
                event = _coconut_match_set_name_event  #921 (line in Coconut source)

                return (_Layout(level, event), [])  #921 (line in Coconut source)

        if not _coconut_match_check_8:  #922 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #922 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #922 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #922 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #922 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, EventEndElement):  #922 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_98  #922 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_99  #922 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_99, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #922 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #922 (line in Coconut source)
                        if not _coconut_match_kwargs:  #922 (line in Coconut source)
                            _coconut_match_check_8 = True  #922 (line in Coconut source)
            if _coconut_match_check_8:  #922 (line in Coconut source)
                level = _coconut_match_set_name_level  #922 (line in Coconut source)
                event = _coconut_match_set_name_event  #922 (line in Coconut source)

                _coconut_where_outer_0 = max(0, level - 1)  #923 (line in Coconut source)
                return (_Layout(_coconut_where_outer_0), _indented(_coconut_where_outer_0, [event,]))  #922 (line in Coconut source)


        if not _coconut_match_check_8:  #924 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #924 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #924 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #924 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #924 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, EventInstruction):  #924 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_101  #924 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_102  #924 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_fields(_coconut_match_temp_102, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #924 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #924 (line in Coconut source)
                        if not _coconut_match_kwargs:  #924 (line in Coconut source)
                            _coconut_match_check_8 = True  #924 (line in Coconut source)
            if _coconut_match_check_8:  #924 (line in Coconut source)
                level = _coconut_match_set_name_level  #924 (line in Coconut source)
                event = _coconut_match_set_name_event  #924 (line in Coconut source)

                return (_Layout(level), _indented(level, [event,]))  #925 (line in Coconut source)

        if not _coconut_match_check_8:  #927 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #927 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("level" not in _coconut_match_kwargs):  #927 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #927 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1]  #927 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, EventComment):  #927 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_fields(_coconut_match_temp_104, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #927 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #927 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_105[0]  #927 (line in Coconut source)
                        if not _coconut_match_kwargs:  #927 (line in Coconut source)
                            _coconut_match_check_8 = True  #927 (line in Coconut source)
            if _coconut_match_check_8:  #927 (line in Coconut source)
                level = _coconut_match_set_name_level  #927 (line in Coconut source)
                text = _coconut_match_set_name_text  #927 (line in Coconut source)

                return (_Layout(level), _indented(level, [EventComment(f" {_words(text)} "),]))  #928 (line in Coconut source)

        if not _coconut_match_check_8:  #930 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #930 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #930 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #930 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #930 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_106  #930 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_107  #930 (line in Coconut source)
                if not _coconut_match_kwargs:  #930 (line in Coconut source)
                    _coconut_match_check_8 = True  #930 (line in Coconut source)
            if _coconut_match_check_8:  #930 (line in Coconut source)
                _coconut_match_check_8 = False  #930 (line in Coconut source)
                if not _coconut_match_check_8:  #930 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_107, EventBeginDocument):  #930 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_match_fields(_coconut_match_temp_107, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #930 (line in Coconut source)
                        if _coconut_match_temp_108 is not None:  #930 (line in Coconut source)
                            _coconut_match_check_8 = True  #930 (line in Coconut source)

                if not _coconut_match_check_8:  #930 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_temp_107  #930 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_109, EventEndDoctype):  #930 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_match_fields(_coconut_match_temp_109, EventEndDoctype, 'EventEndDoctype', 0)  # type: _coconut_matched_fields  #930 (line in Coconut source)
                        if _coconut_match_temp_110 is not None:  #930 (line in Coconut source)
                            _coconut_match_check_8 = True  #930 (line in Coconut source)


            if _coconut_match_check_8:  #930 (line in Coconut source)
                level = _coconut_match_set_name_level  #930 (line in Coconut source)
                event = _coconut_match_set_name_event  #930 (line in Coconut source)

                return (_Layout(level), [event, _newline])  #933 (line in Coconut source)

        if not _coconut_match_check_8:  #934 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #934 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("level" not in _coconut_match_kwargs):  #934 (line in Coconut source)
                if _coconut_match_args[1] is None:  #934 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[0]  #934 (line in Coconut source)
                    if not _coconut_match_kwargs:  #934 (line in Coconut source)
                        _coconut_match_check_8 = True  #934 (line in Coconut source)
            if _coconut_match_check_8:  #934 (line in Coconut source)
                level = _coconut_match_set_name_level  #934 (line in Coconut source)

                return (_Layout(level), [])  #934 (line in Coconut source)

        if not _coconut_match_check_8:  #935 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #935 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #935 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #935 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #935 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_111  #935 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_112  #935 (line in Coconut source)
                if not _coconut_match_kwargs:  #935 (line in Coconut source)
                    _coconut_match_check_8 = True  #935 (line in Coconut source)
            if _coconut_match_check_8:  #935 (line in Coconut source)
                level = _coconut_match_set_name_level  #935 (line in Coconut source)
                event = _coconut_match_set_name_event  #935 (line in Coconut source)

                return (_Layout(level), [event,])  #935 (line in Coconut source)



        if _coconut_match_check_8 is False:  #919 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prettify_next:', _coconut_match_args, _coconut_match_kwargs)  #919 (line in Coconut source)




if TYPE_CHECKING:  #938 (line in Coconut source)
    _Rendering = _coconut.TypeAliasType("_Rendering", '(_coconut.typing.Tuple[_Layout, _Writing])')  # type: _coconut.typing.TypeAlias  #938 (line in Coconut source)
else:  #938 (line in Coconut source)
    _Rendering = _coconut_type_alias('_Rendering', '(_coconut.typing.Tuple[_Layout, _Writing])', _coconut.globals())  #938 (line in Coconut source)



_no_rendering: _Rendering = (_no_layout, _no_writing)  #941 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #941 (line in Coconut source)


def _render(settings: RenderSettings, state: _Rendering, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Rendering, T.List[str]]):  #944 (line in Coconut source)
    """The text of an event, which can come later."""  #945 (line in Coconut source)
    layout, writing = state  #946 (line in Coconut source)
# (without a declaration, there's nothing at the beginning to put a newline after)
    pretty = settings.rsPretty and (  #948 (line in Coconut source)
        settings.rsXMLDeclaration or not (isinstance)(event, EventBeginDocument))  #949 (line in Coconut source)
    new_layout, events = (  #951 (line in Coconut source)
        _prettify(layout, event)  #952 (line in Coconut source)
        if pretty  #953 (line in Coconut source)
        else (layout, [] if event is None else [event,]))  #954 (line in Coconut source)
    pieces: T.List[_coconut.typing.Optional[Event]] = [*events, *([None,] if event is None else [])]  #956 (line in Coconut source)
    steps = list(  #957 (line in Coconut source)
        scan(lambda at, piece: _render_event(settings, at[0], piece), pieces, (writing, [])))  #958 (line in Coconut source)
    return ((new_layout, steps[-1][0]), [text for _, texts in steps for text in texts])  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #944 (line in Coconut source)


def _render_events(settings: RenderSettings, events: _coconut.typing.Iterable[Event]) -> str:  #963 (line in Coconut source)
    """A whole document."""  #964 (line in Coconut source)
    return "".join(_transduce(_partial(_render, settings), _no_rendering, events))  #965 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_events)  #963 (line in Coconut source)


__all__ = [  #968 (line in Coconut source)
    "ParseSettings", "RenderSettings", "DecodeEntities", "DecodeIllegalCharacters"]  #969 (line in Coconut source)
