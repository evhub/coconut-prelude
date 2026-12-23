#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5443c27d

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
class TokenEndElement(_coconut_union_Token, _coconut.typing.NamedTuple("TokenEndElement", [("name", '_TName')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('name',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        name: _TName  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #86 (line in Coconut source)
class TokenContent(_coconut_union_Token, _coconut.typing.NamedTuple("TokenContent", [("content", 'Content')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('content',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        content: Content  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #87 (line in Coconut source)
class TokenComment(_coconut_union_Token, _coconut.typing.NamedTuple("TokenComment", [("text", 'str')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('text',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        text: str  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #88 (line in Coconut source)
class TokenDoctype(_coconut_union_Token, _coconut.typing.NamedTuple("TokenDoctype", [("name", 'str'), ("external", 'Maybe[ExternalID]'), ("entities", 'T.List[(_coconut.typing.Tuple[str, str])]')]), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('name', 'external', 'entities')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        name: str  #89 (line in Coconut source)
        external: Maybe[ExternalID]  #89 (line in Coconut source)
        entities: T.List[(_coconut.typing.Tuple[str, str])]  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, external, entities,) = _coconut.data_field_getters(3)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'external', 'entities'))  #89 (line in Coconut source)
class TokenCDATA(_coconut_union_Token, _coconut.typing.NamedTuple("TokenCDATA", [("text", 'str')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('text',)  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        text: str  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #90 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    Token = TokenXMLDeclaration | TokenInstruction | TokenBeginElement | TokenEndElement | TokenContent | TokenComment | TokenDoctype | TokenCDATA  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _coconut_union_Token.__union_variants__ = (TokenXMLDeclaration, TokenInstruction, TokenBeginElement, TokenEndElement, TokenContent, TokenComment, TokenDoctype, TokenCDATA)  #81 (line in Coconut source)
    _coconut_union_Token.__union__ = _coconut_union_Token  #81 (line in Coconut source)
    Token = _coconut_union_Token  #81 (line in Coconut source)

class _Malformed(Exception):  #93 (line in Coconut source)
    """What was expected at an index (this exception's arguments)."""  #94 (line in Coconut source)


_S = r"[ \t\r\n]*"  #97 (line in Coconut source)
_IDENT = r"[^&<>:?=\"'/;#\[\] \t\r\n]+"  #98 (line in Coconut source)
_NAME = f"{_IDENT}(?::{_IDENT})?"  #99 (line in Coconut source)
_QUOTED = r"""(?:"[^"]*"|'[^']*')"""  #100 (line in Coconut source)
_ATTRIBUTE = fr"""{_S}({_NAME}){_S}={_S}(?:"([^"<]*)"|'([^'<]*)')"""  #101 (line in Coconut source)
_ATTRIBUTES = fr"""((?:{_S}{_NAME}{_S}={_S}(?:"[^"<]*"|'[^'<]*'))*){_S}"""  #102 (line in Coconut source)
_DECLARATION = r"""<!--(?s:.*?)-->|<(?!!--)(?:[^\]<>"']|"[^"]*"|'[^']*')*>|[^\]<>]"""  #103 (line in Coconut source)
_ENTITY = fr"<!ENTITY{_S}(%{_S})?({_IDENT}){_S}({_QUOTED}){_S}>"  #104 (line in Coconut source)

_find_attributes = _re.compile(_ATTRIBUTE).findall  #106 (line in Coconut source)
_find_declared = _re.compile(f"{_ENTITY}|{_DECLARATION}").findall  #107 (line in Coconut source)
_begin = _re.compile(fr"<{_S}({_NAME}){_ATTRIBUTES}(/{_S})?>")  #108 (line in Coconut source)
_end = _re.compile(fr"</{_S}({_NAME}){_S}>")  #109 (line in Coconut source)
_xml_declaration = _re.compile(fr"<\?xml(?={_S}\?|[ \t\r\n]){_ATTRIBUTES}\?>(?:\r?\n)?")  #110 (line in Coconut source)
_instruction = _re.compile(fr"<\?({_IDENT}){_S}((?s:.*?))\?>")  #111 (line in Coconut source)
_comment = _re.compile(r"<!--((?s:.*?))-->")  #112 (line in Coconut source)
_cdata = _re.compile(r"<!\[CDATA\[((?s:.*?))\]\]>")  #113 (line in Coconut source)
_doctype = _re.compile(  #114 (line in Coconut source)
    fr"<!DOCTYPE{_S}({_NAME}){_S}(?:(PUBLIC){_S}({_QUOTED}){_S}({_QUOTED})|(SYSTEM){_S}({_QUOTED}))?{_S}"  #115 (line in Coconut source)
    + fr"(?:\[((?:{_DECLARATION})*)\]{_S})?>(?:\r?\n)?")  #116 (line in Coconut source)
_text = _re.compile(r"[^<&]+")  #118 (line in Coconut source)
_reference = _re.compile(fr"&(?:#x([0-9a-fA-F]+)|#([0-9]+)|({_NAME}));")  #119 (line in Coconut source)
_attribute_content = _re.compile(r"[^&]+|&[^;]*;?")  #120 (line in Coconut source)
# (a tag that hasn't ended yet, as opposed to one that never can)
_unfinished_tag = _re.compile(r"""<(?:[^<>"']|"[^"<]*"|'[^'<]*')*(?:"[^"<]*|'[^'<]*)?\Z""")  #122 (line in Coconut source)
_unfinished_reference = _re.compile(r"&[^; \t\r\n<&]*\Z")  #123 (line in Coconut source)


def _split_name(name: str) -> _TName:  #126 (line in Coconut source)
    prefix, colon, local = name.partition(":")  #127 (line in Coconut source)
    return (prefix, local) if colon else ("", name)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_name)  #126 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _normal(text: str) -> str:  #131 (line in Coconut source)
    """Every end of a line as a newline."""  #132 (line in Coconut source)
    if "\r" in text:  #133 (line in Coconut source)
        return _coconut_tail_call_of(text.replace("\r\n", "\n").replace)("\r", "\n")  #133 (line in Coconut source)
    return text  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal)  #131 (line in Coconut source)


_own_entities = {"lt": "<", "gt": ">", "amp": "&", "quot": '"', "apos": "'"}  #136 (line in Coconut source)


def _is_valid(n: int) -> bool:  #139 (line in Coconut source)
    """Whether XML allows a character."""  #140 (line in Coconut source)
    return n in (0x9, 0xa, 0xd) or 0x20 <= n <= 0xd7ff or 0xe000 <= n <= 0xfffd or 0x10000 <= n <= 0x10ffff  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_valid)  #139 (line in Coconut source)


def _reference_at(settings: ParseSettings, text: str, i: int) -> (_coconut.typing.Tuple[Content, int]):  #144 (line in Coconut source)
    """What a reference that starts at i stands for, and where it ends."""  #145 (line in Coconut source)
    found = _reference.match(text, i)  #146 (line in Coconut source)
    if not found:  #147 (line in Coconut source)
        raise _Malformed("reference", i)  #148 (line in Coconut source)
    hexadecimal, decimal, entity = found.groups()  #149 (line in Coconut source)
    if entity:  #150 (line in Coconut source)
        content = ContentText(_own_entities[entity]) if entity in _own_entities else settings.psDecodeEntities(entity)  #151 (line in Coconut source)
        return (content, found.end())  #152 (line in Coconut source)
# (a number that's longer than any character's isn't worth reading)
    digits = (hexadecimal or decimal).lstrip("0")  #154 (line in Coconut source)
    n = int(digits or "0", 16 if hexadecimal else 10) if len(digits) < 9 else -1  #155 (line in Coconut source)
    _coconut_case_match_to_0 = Just(chr(n)) if _is_valid(n) else settings.psDecodeIllegalCharacters(n)  #156 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #157 (line in Coconut source)
    if TYPE_CHECKING:  #157 (line in Coconut source)
        _coconut_match_set_name_char = _coconut_sentinel  #157 (line in Coconut source)
        char = _coconut_sentinel  #157 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #157 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #157 (line in Coconut source)
            _coconut_match_set_name_char = _coconut_match_temp_0[0]  #157 (line in Coconut source)
            _coconut_case_match_check_0 = True  #157 (line in Coconut source)
    if _coconut_case_match_check_0:  #157 (line in Coconut source)
        char = _coconut_match_set_name_char  #157 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #157 (line in Coconut source)
        return (ContentText(char), found.end())  #158 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #159 (line in Coconut source)
        raise _Malformed(  #160 (line in Coconut source)
            f"Invalid character from {'hexadecimal' if hexadecimal else 'decimal'} character reference.", i)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference_at)  #144 (line in Coconut source)


def _contents(settings: ParseSettings, value: str, i: int) -> T.List[Content]:  #165 (line in Coconut source)
    """An attribute's value, which starts at i."""  #166 (line in Coconut source)
    return [ContentText(_normal(value)),] if value and "&" not in value else [  #167 (line in Coconut source)
        ContentText(_normal(piece.group())) if piece.group()[0] != "&"  #168 (line in Coconut source)
        else _whole_reference(settings, piece.group(), i)  #169 (line in Coconut source)
        for piece in _attribute_content.finditer(value)]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #165 (line in Coconut source)


def _whole_reference(settings: ParseSettings, piece: str, i: int) -> Content:  #174 (line in Coconut source)
    try:  #175 (line in Coconut source)
        return _reference_at(settings, piece, 0)[0]  #176 (line in Coconut source)
    except _Malformed as err:  #177 (line in Coconut source)
        raise _Malformed(err.args[0], i) from None  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_reference)  #174 (line in Coconut source)


def _attributes(settings: ParseSettings, text: str, i: int) -> T.List[_TAttribute]:  #181 (line in Coconut source)
    return [  #182 (line in Coconut source)
        (_split_name(name), _contents(settings, double or single, i))  #183 (line in Coconut source)
        for name, double, single in _find_attributes(text)  #184 (line in Coconut source)
        ] if text else []  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes)  #181 (line in Coconut source)


def _declared_entities(subset: _coconut.typing.Optional[str]) -> T.List[(_coconut.typing.Tuple[str, str])]:  #188 (line in Coconut source)
    return [(name, quoted[1:-1]) for parameter, name, quoted in _find_declared(subset or "") if name and not parameter]  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declared_entities)  #188 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _tag_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #193 (line in Coconut source)
    """The token that starts with a < at i, and where it ends, unless it isn't one."""  #194 (line in Coconut source)
    _coconut_case_match_to_1 = text[i + 1:i + 2]  #195 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #196 (line in Coconut source)
    if TYPE_CHECKING:  #196 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #196 (line in Coconut source)
    if _coconut_case_match_to_1 == "/":  #196 (line in Coconut source)
        _coconut_case_match_check_1 = True  #196 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #196 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_end.match(text, i), lambda found: TokenEndElement(_split_name(found[1])))  #197 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #198 (line in Coconut source)
        if _coconut_case_match_to_1 == "?":  #198 (line in Coconut source)
            _coconut_case_match_check_1 = True  #198 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #198 (line in Coconut source)
            return _coconut_tail_call_of(_instruction_at)(settings, text, i)  #199 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #200 (line in Coconut source)
        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #200 (line in Coconut source)
        if _coconut_case_match_to_1 == "!":  #200 (line in Coconut source)
            _coconut_case_match_check_1 = True  #200 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #200 (line in Coconut source)
            return _coconut_tail_call_of(_marked_at)(settings, text, i)  #201 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #202 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_begin.match(text, i), lambda found: (  #203 (line in Coconut source)
            TokenBeginElement(_split_name(found[1]), _attributes(settings, found[2], i), bool(found[3]), 0)))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_at)  #193 (line in Coconut source)


def _found(found: _coconut.typing.Optional[_re.Match[str]], make: _coconut.typing.Callable[[_re.Match[str]], Token]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #208 (line in Coconut source)
    return None if found is None else (make(found), found.end())  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #208 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _instruction_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #212 (line in Coconut source)
    declaration = _xml_declaration.match(text, i)  #213 (line in Coconut source)
    if declaration:  #214 (line in Coconut source)
        return (TokenXMLDeclaration(_attributes(settings, declaration[1], i)), declaration.end())  #215 (line in Coconut source)
    found = _instruction.match(text, i)  #216 (line in Coconut source)
# (<?xml ...?> with something else in it isn't an instruction either)
    return _coconut_tail_call_of(_found)(  #218 (line in Coconut source)
        found if found and found[1] != "xml" else None, lambda found: TokenInstruction(Instruction(found[1], found[2])))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_instruction_at)  #212 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def _marked_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #223 (line in Coconut source)
    """The same, for one that starts with <!."""  #224 (line in Coconut source)
    if text.startswith("<!--", i):  #225 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_comment.match(text, i), lambda found: TokenComment(found[1]))  #226 (line in Coconut source)
    if text.startswith("<![CDATA[", i):  #227 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_cdata.match(text, i), lambda found: TokenCDATA(found[1]))  #228 (line in Coconut source)
    return _coconut_tail_call_of(_found)(_doctype.match(text, i), _coconut_partial(_doctype_token, settings))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marked_at)  #223 (line in Coconut source)


def _doctype_token(settings: ParseSettings, found: _re.Match[str]) -> Token:  #232 (line in Coconut source)
    name, public, public_id, public_uri, system, system_uri, subset = found.groups()  #233 (line in Coconut source)
    external: Maybe[ExternalID] = (  #234 (line in Coconut source)
        Just(PublicID(public_id[1:-1], public_uri[1:-1])) if public  #235 (line in Coconut source)
        else Just(SystemID(system_uri[1:-1])) if system  #236 (line in Coconut source)
        else nothing)  #237 (line in Coconut source)
    entities = [] if settings.psIgnoreInternalEntityDeclarations else _declared_entities(subset)  #239 (line in Coconut source)
    return TokenDoctype(name, external, entities)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doctype_token)  #232 (line in Coconut source)


def _token_at(settings: ParseSettings, text: str, i: int, at_end: bool) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #243 (line in Coconut source)
    """
    The token at i, and where it ends, or None if that depends on what comes
    next. Raises a _Malformed if there can't be one.
    """  #247 (line in Coconut source)
    if text[i] == "&":  #248 (line in Coconut source)
        if not at_end and _unfinished_reference.match(text, i):  #249 (line in Coconut source)
            return None  #250 (line in Coconut source)
        content, end = _reference_at(settings, text, i)  #251 (line in Coconut source)
        return (TokenContent(content), end)  #252 (line in Coconut source)
    if text[i] != "<":  #253 (line in Coconut source)
        found = _text.match(text, i)  #254 (line in Coconut source)
        if found is None or (found.end() == len(text) and not at_end):  #255 (line in Coconut source)
            return None  #256 (line in Coconut source)
        return (TokenContent(ContentText(_normal(found[0]))), found.end())  #257 (line in Coconut source)
    token = _tag_at(settings, text, i)  #258 (line in Coconut source)
# (the newline after some of them belongs to them)
    if token is None or (  #260 (line in Coconut source)
        token[1] == len(text) and not at_end and (isinstance)(token[0], (TokenXMLDeclaration, TokenDoctype))):  #261 (line in Coconut source)
        if at_end or (token is None and _cannot_end(text, i)):  #263 (line in Coconut source)
            raise _Malformed(_expected(text, i), i)  #264 (line in Coconut source)
        return None  #265 (line in Coconut source)
    return token  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token_at)  #243 (line in Coconut source)


def _cannot_end(text: str, i: int) -> bool:  #269 (line in Coconut source)
    """Whether a tag isn't one, whatever comes next."""  #270 (line in Coconut source)
    return text[i + 1:i + 2] not in ("", "!", "?") and not _unfinished_tag.match(text, i)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cannot_end)  #269 (line in Coconut source)


def _expected(text: str, i: int) -> str:  #274 (line in Coconut source)
    return ("close tag" if text.startswith("</", i)  #275 (line in Coconut source)
        else "instruction" if text.startswith("<?", i)  #276 (line in Coconut source)
        else "comment" if text.startswith("<!--", i)  #277 (line in Coconut source)
        else "CDATA" if text.startswith("<![", i)  #278 (line in Coconut source)
        else "DOCTYPE" if text.startswith("<!", i)  #279 (line in Coconut source)
        else "open tag")  #280 (line in Coconut source)


# Tokens from text. The state is the text that's left, and where it starts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #274 (line in Coconut source)


class _Unread(_coconut.typing.NamedTuple("_Unread", [("text", 'str'), ("position", 'Position')])):  #287 (line in Coconut source)
    __slots__ = ()  #287 (line in Coconut source)
    _coconut_is_data = True  #287 (line in Coconut source)
    __match_args__ = ('text', 'position')  #287 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #287 (line in Coconut source)
    def __eq__(self, other):  #287 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #287 (line in Coconut source)
    def __hash__(self):  #287 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #287 (line in Coconut source)
    if not TYPE_CHECKING:  #287 (line in Coconut source)
        text: str  #287 (line in Coconut source)
        position: Position  #287 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #287 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #287 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #287 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #287 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #287 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, position,) = _coconut.data_field_getters(2)  #287 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #287 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'position'))  #287 (line in Coconut source)
class _Failed(_coconut.typing.NamedTuple("_Failed", [("error", 'Exception')])):  #288 (line in Coconut source)
    __slots__ = ()  #288 (line in Coconut source)
    _coconut_is_data = True  #288 (line in Coconut source)
    __match_args__ = ('error',)  #288 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #288 (line in Coconut source)
    def __eq__(self, other):  #288 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #288 (line in Coconut source)
    def __hash__(self):  #288 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        error: Exception  #288 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #288 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #288 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #288 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #288 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #288 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #288 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #288 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #288 (line in Coconut source)


_unread = _Unread("", Position(1, 1, 0))  #291 (line in Coconut source)


if TYPE_CHECKING:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    def _tokenize(settings: ParseSettings, state: T.Any, chunk: _coconut.typing.Optional[str]) -> _Step:  #294 (line in Coconut source)
        """
    Reads tokens, each with where it is. When one's malformed, the ones before
    it still come out first, and then the next step raises.
    """  #294 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #294 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(settings: ParseSettings, state: T.Any, chunk: _coconut.typing.Optional[str]) -> None:  #294 (line in Coconut source)
        if _coconut.isinstance(state, _Failed) or _coconut.isinstance(state, _Unread):  #294 (line in Coconut source)
            pass  #294 (line in Coconut source)
        else:  #294 (line in Coconut source)
            _coconut.match_must_be_total(state)  #294 (line in Coconut source)

else:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    @_coconut_match_params('2 settings, state, chunk', {"settings": 'ParseSettings', "state": 'T.Any', "chunk": '_coconut.typing.Optional[str]', "return": '_Step'})  #298 (line in Coconut source)
    def _tokenize(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #294 (line in Coconut source)
        """
    Reads tokens, each with where it is. When one's malformed, the ones before
    it still come out first, and then the next step raises.
    """  #294 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #294 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #294 (line in Coconut source)

        if TYPE_CHECKING:  #294 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #294 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #294 (line in Coconut source)
        if not _coconut_match_check_0:  #300 (line in Coconut source)
            if TYPE_CHECKING:  #300 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #300 (line in Coconut source)
                err = _coconut_sentinel  #300 (line in Coconut source)
            if _coconut_match_args_len == 3:  #300 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #300 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _Failed):  #300 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _Failed and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, _Failed, '_Failed', 1)  #300 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #300 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_2[0]  #300 (line in Coconut source)
                        if not _coconut_match_kwargs:  #300 (line in Coconut source)
                            _coconut_match_check_0 = True  #300 (line in Coconut source)
            if _coconut_match_check_0:  #300 (line in Coconut source)
                err = _coconut_match_set_name_err  #300 (line in Coconut source)

                raise err  #301 (line in Coconut source)

        if not _coconut_match_check_0:  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #302 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #302 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #302 (line in Coconut source)
                _coconut_match_set_name_position = _coconut_sentinel  #302 (line in Coconut source)
                _coconut_match_set_name_chunk = _coconut_sentinel  #302 (line in Coconut source)
                settings = _coconut_sentinel  #302 (line in Coconut source)
                text = _coconut_sentinel  #302 (line in Coconut source)
                position = _coconut_sentinel  #302 (line in Coconut source)
                chunk = _coconut_sentinel  #302 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("settings" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("chunk" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #302 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #302 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("chunk")  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, _Unread):  #302 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Unread and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, _Unread, '_Unread', 2)  #302 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_4  #302 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #302 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[0]  #302 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_5[1]  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_0 = True  #302 (line in Coconut source)
            if _coconut_match_check_0:  #302 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #302 (line in Coconut source)
                text = _coconut_match_set_name_text  #302 (line in Coconut source)
                position = _coconut_match_set_name_position  #302 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #302 (line in Coconut source)

                return _coconut_tail_call_of(_tokens_from)(settings, text + (chunk or ""), 0, position, chunk is None, ())  #303 (line in Coconut source)



        if _coconut_match_check_0 is False:  #294 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tokenize:', _coconut_match_args, _coconut_match_kwargs)  #294 (line in Coconut source)




@_coconut_tco  #306 (line in Coconut source)
def _tokens_from(  #306 (line in Coconut source)
    settings: ParseSettings, text: str, i: int, position: Position, at_end: bool, found: T.Any  #307 (line in Coconut source)
    ) -> _Step:  #308 (line in Coconut source)
    while True:  #306 (line in Coconut source)
        if i == len(text):  #309 (line in Coconut source)
            return (_Unread("", position), _in_order(found))  #310 (line in Coconut source)
        try:  #311 (line in Coconut source)
            token = _token_at(settings, text, i, at_end)  #312 (line in Coconut source)
        except _Malformed as err:  #313 (line in Coconut source)
            failure = ParseError([err.args[0],], "Failed reading", position)  #314 (line in Coconut source)
            return (_Failed(failure), _in_order(found))  #315 (line in Coconut source)
        if token is None:  #316 (line in Coconut source)
            return (_Unread(text[i:], position), _in_order(found))  #317 (line in Coconut source)
        end = position.after(text[i:token[1]])  #318 (line in Coconut source)
        try:  #319 (line in Coconut source)
            _coconut_tre_check_0 = _tokens_from is _coconut_recursive_func_0  #319 (line in Coconut source)
        except _coconut.NameError:  #319 (line in Coconut source)
            _coconut_tre_check_0 = False  #319 (line in Coconut source)
        if _coconut_tre_check_0:  #319 (line in Coconut source)
            (settings, text, i, position, at_end, found,) = (settings, text, token[1], end, at_end, ((PositionRange(position, end), token[0]), found),)  #319 (line in Coconut source)
            continue  #319 (line in Coconut source)
        else:  #319 (line in Coconut source)
            return _coconut_tail_call_of(_tokens_from)(settings, text, token[1], end, at_end, ((PositionRange(position, end), token[0]), found))  #319 (line in Coconut source)
        return None  #306 (line in Coconut source)


_coconut_recursive_func_0 = _tokens_from  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens_from)  #306 (line in Coconut source)


def _in_order(linked: T.Any) -> T.List[T.Any]:  #322 (line in Coconut source)
    return list(unfold(lambda cell: cell or None, linked))[::-1]  #322 (line in Coconut source)


# Events from tokens. The state is the entities that have been declared, and the namespaces of
# each element that's open, innermost first:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #322 (line in Coconut source)


class _Level(_coconut.typing.NamedTuple("_Level", [("default", 'Maybe[str]'), ("prefixes", 'T.Mapping[str, str]')])):  #329 (line in Coconut source)
    __slots__ = ()  #329 (line in Coconut source)
    _coconut_is_data = True  #329 (line in Coconut source)
    __match_args__ = ('default', 'prefixes')  #329 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #329 (line in Coconut source)
    def __eq__(self, other):  #329 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #329 (line in Coconut source)
    def __hash__(self):  #329 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #329 (line in Coconut source)
    if not TYPE_CHECKING:  #329 (line in Coconut source)
        default: Maybe[str]  #329 (line in Coconut source)
        prefixes: T.Mapping[str, str]  #329 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #329 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #329 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #329 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #329 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #329 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default, prefixes,) = _coconut.data_field_getters(2)  #329 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #329 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('default', 'prefixes'))  #329 (line in Coconut source)


_top = _Level(nothing, {})  #332 (line in Coconut source)
_XML_NAMESPACE = "http://www.w3.org/XML/1998/namespace"  #333 (line in Coconut source)


def _is_xmlns(name: _TName) -> bool:  #336 (line in Coconut source)
    return name[0] == "xmlns" or name == ("", "xmlns")  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_xmlns)  #336 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _declare(level: _Level, attribute: _TAttribute) -> _Level:  #339 (line in Coconut source)
    (prefix, local), value = attribute  #340 (line in Coconut source)
    namespace = _flat(value)  #341 (line in Coconut source)
    if prefix:  #342 (line in Coconut source)
        return _coconut_tail_call_of(level._replace)(prefixes={**level.prefixes, local: namespace})  #343 (line in Coconut source)
    return _coconut_tail_call_of(level._replace)(default=Just(namespace) if namespace else nothing)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declare)  #339 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def _to_name(is_attribute: bool, level: _Level, name: _TName) -> Name:  #347 (line in Coconut source)
    prefix, local = name  #348 (line in Coconut source)
    if not prefix:  #349 (line in Coconut source)
        return _coconut_tail_call_of(_name)(local, None if is_attribute or not (isinstance)(level.default, Just) else level.default.x, None)  #350 (line in Coconut source)
    return _coconut_tail_call_of(_name)(local, _XML_NAMESPACE if prefix == "xml" else level.prefixes.get(prefix), prefix)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_name)  #347 (line in Coconut source)


@_lru_cache(1024)  #354 (line in Coconut source)
@_coconut_tco  #355 (line in Coconut source)
def _name(local: str, namespace: _coconut.typing.Optional[str], prefix: _coconut.typing.Optional[str]) -> Name:  #355 (line in Coconut source)
    """A document's names are mostly the same ones, so this saves memory."""  #356 (line in Coconut source)
    return _coconut_tail_call_of(Name)(local, nothing if namespace is None else Just(namespace), nothing if prefix is None else Just(prefix))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #354 (line in Coconut source)


if TYPE_CHECKING:  #360 (line in Coconut source)
    def _token_to_events(settings: ParseSettings, entities: T.Any, levels: T.Any, token: Token) -> (_coconut.typing.Tuple[T.Any, T.Any, T.List[Event]]):  #360 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #360 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(settings: ParseSettings, entities: T.Any, levels: T.Any, token: Token) -> None:  #360 (line in Coconut source)
        if _coconut.isinstance(token, TokenBeginElement) or _coconut.isinstance(token, TokenEndElement) or _coconut.isinstance(token, TokenDoctype) or _coconut.isinstance(token, TokenComment) or _coconut.isinstance(token, TokenCDATA) or _coconut.isinstance(token, TokenInstruction) or _coconut.isinstance(token, TokenXMLDeclaration):  #360 (line in Coconut source)
            pass  #360 (line in Coconut source)
        elif _coconut.isinstance(token, TokenContent):  #360 (line in Coconut source)
            _coconut.match_unhandled(token)  #360 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = token[0]  #360 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ContentText, 1)[0] or ContentText) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ContentEntity, 1)[0] or ContentEntity):  #360 (line in Coconut source)
                pass  #360 (line in Coconut source)
            else:  #360 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #360 (line in Coconut source)
        else:  #360 (line in Coconut source)
            _coconut.match_must_be_total(token)  #360 (line in Coconut source)

else:  #360 (line in Coconut source)
    @_coconut_match_params('0 settings, entities, levels, token', {"settings": 'ParseSettings', "entities": 'T.Any', "levels": 'T.Any', "token": 'Token', "return": '(_coconut.typing.Tuple[T.Any, T.Any, T.List[Event]])'})  #360 (line in Coconut source)
    def _token_to_events(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #360 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #360 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #360 (line in Coconut source)

        if TYPE_CHECKING:  #360 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #360 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #360 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #360 (line in Coconut source)
        if not _coconut_match_check_1:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #362 (line in Coconut source)
            if TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_sentinel  #362 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_sentinel  #362 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #362 (line in Coconut source)
                entities = _coconut_sentinel  #362 (line in Coconut source)
                levels = _coconut_sentinel  #362 (line in Coconut source)
                token = _coconut_sentinel  #362 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("entities" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("levels" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("token" in _coconut_match_kwargs)):  #362 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entities")  #362 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("levels")  #362 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("token")  #362 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TokenContent):  #362 (line in Coconut source)
                    _coconut_match_set_name_entities = _coconut_match_temp_6  #362 (line in Coconut source)
                    _coconut_match_set_name_levels = _coconut_match_temp_7  #362 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_8  #362 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TokenContent and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, TokenContent, 'TokenContent', 1)  #362 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #362 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #362 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, ContentText):  #362 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #362 (line in Coconut source)
                                if not _coconut_match_kwargs:  #362 (line in Coconut source)
                                    _coconut_match_check_1 = True  #362 (line in Coconut source)
            if _coconut_match_check_1:  #362 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #362 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #362 (line in Coconut source)
                token = _coconut_match_set_name_token  #362 (line in Coconut source)

                return (entities, levels, [EventContent(token.content),])  #364 (line in Coconut source)

        if not _coconut_match_check_1:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #365 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #365 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_sentinel  #365 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_sentinel  #365 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #365 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #365 (line in Coconut source)
                _coconut_match_set_name_closed = _coconut_sentinel  #365 (line in Coconut source)
                settings = _coconut_sentinel  #365 (line in Coconut source)
                entities = _coconut_sentinel  #365 (line in Coconut source)
                levels = _coconut_sentinel  #365 (line in Coconut source)
                name = _coconut_sentinel  #365 (line in Coconut source)
                attributes = _coconut_sentinel  #365 (line in Coconut source)
                closed = _coconut_sentinel  #365 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #365 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #365 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #365 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #365 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3]  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, TokenBeginElement):  #365 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is TokenBeginElement and _coconut.len(_coconut_match_temp_12) == 4 else _coconut_match_data_fields(_coconut_match_temp_12, TokenBeginElement, 'TokenBeginElement', 4)  #365 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #365 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #365 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_13[1]  #365 (line in Coconut source)
                        _coconut_match_set_name_closed = _coconut_match_temp_13[2]  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_1 = True  #365 (line in Coconut source)
            if _coconut_match_check_1:  #365 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #365 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #365 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #365 (line in Coconut source)
                name = _coconut_match_set_name_name  #365 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #365 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #365 (line in Coconut source)

                declared = [attribute for attribute in attributes if _is_xmlns(attribute[0])]  #366 (line in Coconut source)
                level = reduce(_declare, declared, levels[0] if levels else _top)  #367 (line in Coconut source)
                event_name = _to_name(False, level, name)  #368 (line in Coconut source)
                kept = attributes if settings.psRetainNamespaces or not declared else [  #369 (line in Coconut source)
                    attribute for attribute in attributes if not _is_xmlns(attribute[0])]  #370 (line in Coconut source)
                begin = EventBeginElement(event_name, [(  #372 (line in Coconut source)
                        Name(f"xmlns:{key[1]}") if key[0] == "xmlns" else _to_name(True, level, key),  #374 (line in Coconut source)
                        _resolved(settings, entities, value) if entities else value)  #375 (line in Coconut source)
                    for key, value in kept])  #377 (line in Coconut source)
                if closed:  #379 (line in Coconut source)
                    return (entities, levels, [begin, EventEndElement(event_name)])  #380 (line in Coconut source)
                return (entities, (level, levels), [begin,])  #381 (line in Coconut source)

        if not _coconut_match_check_1:  #382 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #382 (line in Coconut source)
            if TYPE_CHECKING:  #382 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #382 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_sentinel  #382 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_sentinel  #382 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #382 (line in Coconut source)
                entities = _coconut_sentinel  #382 (line in Coconut source)
                levels = _coconut_sentinel  #382 (line in Coconut source)
                name = _coconut_sentinel  #382 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #382 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #382 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #382 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, TokenEndElement):  #382 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is TokenEndElement and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, TokenEndElement, 'TokenEndElement', 1)  #382 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #382 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_1 = True  #382 (line in Coconut source)
            if _coconut_match_check_1:  #382 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #382 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #382 (line in Coconut source)
                name = _coconut_match_set_name_name  #382 (line in Coconut source)

                level, outer = levels or (_top, ())  #383 (line in Coconut source)
                return (entities, outer, [EventEndElement(_to_name(False, level, name)),])  #384 (line in Coconut source)

        if not _coconut_match_check_1:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #385 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #385 (line in Coconut source)
                settings = _coconut_sentinel  #385 (line in Coconut source)
                entities = _coconut_sentinel  #385 (line in Coconut source)
                levels = _coconut_sentinel  #385 (line in Coconut source)
                token = _coconut_sentinel  #385 (line in Coconut source)
                name = _coconut_sentinel  #385 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("settings" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("entities" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("levels" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("token" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("settings")  #385 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entities")  #385 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("levels")  #385 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("token")  #385 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, TokenContent):  #385 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_temp_16  #385 (line in Coconut source)
                    _coconut_match_set_name_entities = _coconut_match_temp_17  #385 (line in Coconut source)
                    _coconut_match_set_name_levels = _coconut_match_temp_18  #385 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_19  #385 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is TokenContent and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, TokenContent, 'TokenContent', 1)  #385 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #385 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20[0]  #385 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_21, ContentEntity):  #385 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #385 (line in Coconut source)
                            if _coconut_match_temp_22 is not None:  #385 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_22[0]  #385 (line in Coconut source)
                                if not _coconut_match_kwargs:  #385 (line in Coconut source)
                                    _coconut_match_check_1 = True  #385 (line in Coconut source)
            if _coconut_match_check_1:  #385 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #385 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #385 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #385 (line in Coconut source)
                token = _coconut_match_set_name_token  #385 (line in Coconut source)
                name = _coconut_match_set_name_name  #385 (line in Coconut source)

                expanded = _expand(settings, entities, [token,]) if name in entities else None  #386 (line in Coconut source)
                if expanded is None:  #387 (line in Coconut source)
                    return (entities, levels, [EventContent(token.content),])  #388 (line in Coconut source)
                inner_levels, events = _events_of(settings, levels, expanded)  #389 (line in Coconut source)
                return (entities, inner_levels, events)  #390 (line in Coconut source)

        if not _coconut_match_check_1:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #391 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_match_set_name_external = _coconut_sentinel  #391 (line in Coconut source)
                _coconut_match_set_name_declared = _coconut_sentinel  #391 (line in Coconut source)
                entities = _coconut_sentinel  #391 (line in Coconut source)
                levels = _coconut_sentinel  #391 (line in Coconut source)
                name = _coconut_sentinel  #391 (line in Coconut source)
                external = _coconut_sentinel  #391 (line in Coconut source)
                declared = _coconut_sentinel  #391 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #391 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #391 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #391 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3]  #391 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, TokenDoctype):  #391 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is TokenDoctype and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, TokenDoctype, 'TokenDoctype', 3)  #391 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #391 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #391 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_24[1]  #391 (line in Coconut source)
                        _coconut_match_set_name_declared = _coconut_match_temp_24[2]  #391 (line in Coconut source)
                        if not _coconut_match_kwargs:  #391 (line in Coconut source)
                            _coconut_match_check_1 = True  #391 (line in Coconut source)
            if _coconut_match_check_1:  #391 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #391 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #391 (line in Coconut source)
                name = _coconut_match_set_name_name  #391 (line in Coconut source)
                external = _coconut_match_set_name_external  #391 (line in Coconut source)
                declared = _coconut_match_set_name_declared  #391 (line in Coconut source)

                return ({**dict(reversed(declared)), **entities}, levels, [EventBeginDoctype(name, external), EventEndDoctype()])  #392 (line in Coconut source)

        if not _coconut_match_check_1:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #393 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #393 (line in Coconut source)
                entities = _coconut_sentinel  #393 (line in Coconut source)
                levels = _coconut_sentinel  #393 (line in Coconut source)
                text = _coconut_sentinel  #393 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #393 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #393 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, TokenComment):  #393 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is TokenComment and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, TokenComment, 'TokenComment', 1)  #393 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #393 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_26[0]  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_1 = True  #393 (line in Coconut source)
            if _coconut_match_check_1:  #393 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #393 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #393 (line in Coconut source)
                text = _coconut_match_set_name_text  #393 (line in Coconut source)

                return (entities, levels, [EventComment(text),])  #393 (line in Coconut source)

        if not _coconut_match_check_1:  #394 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #394 (line in Coconut source)
            if TYPE_CHECKING:  #394 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #394 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_sentinel  #394 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_sentinel  #394 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #394 (line in Coconut source)
                entities = _coconut_sentinel  #394 (line in Coconut source)
                levels = _coconut_sentinel  #394 (line in Coconut source)
                text = _coconut_sentinel  #394 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #394 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #394 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #394 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, TokenCDATA):  #394 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is TokenCDATA and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, TokenCDATA, 'TokenCDATA', 1)  #394 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #394 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_28[0]  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_1 = True  #394 (line in Coconut source)
            if _coconut_match_check_1:  #394 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #394 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #394 (line in Coconut source)
                text = _coconut_match_set_name_text  #394 (line in Coconut source)

                return (entities, levels, [EventCDATA(text),])  #394 (line in Coconut source)

        if not _coconut_match_check_1:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #395 (line in Coconut source)
            if TYPE_CHECKING:  #395 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #395 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_sentinel  #395 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_sentinel  #395 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut_sentinel  #395 (line in Coconut source)
                entities = _coconut_sentinel  #395 (line in Coconut source)
                levels = _coconut_sentinel  #395 (line in Coconut source)
                instruction = _coconut_sentinel  #395 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #395 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #395 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #395 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3]  #395 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, TokenInstruction):  #395 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is TokenInstruction and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, TokenInstruction, 'TokenInstruction', 1)  #395 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #395 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_30[0]  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_1 = True  #395 (line in Coconut source)
            if _coconut_match_check_1:  #395 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #395 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #395 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #395 (line in Coconut source)

                return (entities, levels, [EventInstruction(instruction),])  #395 (line in Coconut source)

        if not _coconut_match_check_1:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #396 (line in Coconut source)
            if TYPE_CHECKING:  #396 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #396 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_sentinel  #396 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_sentinel  #396 (line in Coconut source)
                entities = _coconut_sentinel  #396 (line in Coconut source)
                levels = _coconut_sentinel  #396 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #396 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #396 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #396 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3]  #396 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, TokenXMLDeclaration):  #396 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is TokenXMLDeclaration and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, TokenXMLDeclaration, 'TokenXMLDeclaration', 1)  #396 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_1 = True  #396 (line in Coconut source)
            if _coconut_match_check_1:  #396 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #396 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #396 (line in Coconut source)

                return (entities, levels, [])  #396 (line in Coconut source)



        if _coconut_match_check_1 is False:  #360 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_to_events:', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)




def _events_of(settings: ParseSettings, levels: T.Any, tokens: _coconut.typing.Iterable[Token]) -> (_coconut.typing.Tuple[T.Any, T.List[Event]]):  #399 (line in Coconut source)
    """The events of what an entity stands for."""  #400 (line in Coconut source)
    states = list(scan(lambda at, token: _token_to_events(settings, {}, at[1], token), tokens, ({}, levels, [])))  #401 (line in Coconut source)
    return (states[-1][1], [event for _, _, events in states for event in events])  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_events_of)  #399 (line in Coconut source)


def _resolved(settings: ParseSettings, entities: T.Any, value: T.List[Content]) -> T.List[Content]:  #405 (line in Coconut source)
    """An attribute's value, with what its entities stand for."""  #406 (line in Coconut source)
    return [  #407 (line in Coconut source)
        token.content  #408 (line in Coconut source)
        for content in value  #409 (line in Coconut source)
        for token in (lambda _coconut_x: ([TokenContent(content),] if _coconut_x is None else _coconut_x))(_expand(settings, entities, [TokenContent(content),])) if  #410 (line in Coconut source)
        (isinstance)(token, TokenContent)  #411 (line in Coconut source)
        ] if any(((isinstance)(content, ContentEntity) for content in value)) else value  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #405 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def _expand(settings: ParseSettings, entities: T.Any, tokens: T.List[Token]) -> _coconut.typing.Optional[T.List[Token]]:  #415 (line in Coconut source)
    """
    What there is instead of the entities in some tokens, or None if one isn't
    known, isn't well formed, or comes to too much. Each entity that's
    replaced counts, so an entity that has itself in it does too.
    """  #420 (line in Coconut source)

    @_coconut_tco  #422 (line in Coconut source)
    def go(waiting: T.Any, size: int, found: T.Any) -> _coconut.typing.Optional[T.List[Token]]:  #422 (line in Coconut source)
        while True:  #422 (line in Coconut source)
            if size > settings.psEntityExpansionSizeLimit:  #423 (line in Coconut source)
                return None  #424 (line in Coconut source)
            if not waiting:  #425 (line in Coconut source)
                return _coconut_tail_call_of(_in_order)(found)  #426 (line in Coconut source)
            token, rest = waiting  #427 (line in Coconut source)
            if not ((isinstance)(token, TokenContent) and (isinstance)(token.content, ContentEntity)):  #428 (line in Coconut source)
                try:  #429 (line in Coconut source)
                    _coconut_tre_check_0 = go is _coconut_recursive_func_1  #429 (line in Coconut source)
                except _coconut.NameError:  #429 (line in Coconut source)
                    _coconut_tre_check_0 = False  #429 (line in Coconut source)
                if _coconut_tre_check_0:  #429 (line in Coconut source)
                    (waiting, size, found,) = (rest, size + len(_render_token(token).encode()), (token, found),)  #429 (line in Coconut source)
                    continue  #429 (line in Coconut source)
                else:  #429 (line in Coconut source)
                    return _coconut_tail_call_of(go)(rest, size + len(_render_token(token).encode()), (token, found))  #429 (line in Coconut source)

            inside = _inside(settings, entities, token.content.name)  #430 (line in Coconut source)
            if inside is None:  #433 (line in Coconut source)
                return None  #431 (line in Coconut source)
            return _coconut_tail_call_of(go)(reduce(lambda linked, inner: (inner, linked), reversed(inside), rest), size + 1, found)  #434 (line in Coconut source)
            return None  #422 (line in Coconut source)

    _coconut_recursive_func_1 = go  #422 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut, "Token": lambda: Token})  #422 (line in Coconut source)


    return _coconut_tail_call_of(go)(reduce(lambda linked, token: (token, linked), reversed(tokens), ()), 0, ())  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #415 (line in Coconut source)


def _inside(settings: ParseSettings, entities: T.Any, name: str) -> _coconut.typing.Optional[T.List[Token]]:  #440 (line in Coconut source)
    if name not in entities:  #441 (line in Coconut source)
        return None  #442 (line in Coconut source)
    try:  #443 (line in Coconut source)
        return [token for _, token in _transduce(_partial(_tokenize, settings), _unread, [entities[name],])]  #444 (line in Coconut source)
    except ParseError:  #445 (line in Coconut source)
        return None  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #440 (line in Coconut source)


_no_events = ({}, ())  #449 (line in Coconut source)


def _eventize(settings: ParseSettings, at: _Step, positioned: T.Any) -> _Step:  #452 (line in Coconut source)
    """Events with where they are, from a token with where it is."""  #453 (line in Coconut source)
    position, token = positioned  #454 (line in Coconut source)
    (entities_before, levels_before), _ = at  #455 (line in Coconut source)
    entities, levels, events = _token_to_events(settings, entities_before, levels_before, token)  #456 (line in Coconut source)
    return ((entities, levels), [(Just(position), event) for event in events])  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eventize)  #452 (line in Coconut source)


_no_text = (_unread, _no_events)  #460 (line in Coconut source)


def _parse_step(settings: ParseSettings, state: T.Any, chunk: _coconut.typing.Optional[str]) -> _Step:  #463 (line in Coconut source)
    """Events with where they are, from text, but without the beginning and the end of the document."""  #464 (line in Coconut source)
    unread, at = state  #465 (line in Coconut source)
# (a byte order mark isn't part of the document)
    text = chunk.removeprefix("\ufeff") if chunk and unread == _unread else chunk  #467 (line in Coconut source)
    new_unread, tokens = _tokenize(settings, unread, text)  #468 (line in Coconut source)
    states = list(scan(_partial(_eventize, settings), tokens, (at, [])))  #469 (line in Coconut source)
    return ((new_unread, states[-1][0]), flatten(map(_coconut.operator.itemgetter((1)), states)))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_step)  #463 (line in Coconut source)


def _parse_events(settings: ParseSettings, text: str) -> _coconut.typing.Iterable[T.Any]:  #473 (line in Coconut source)
    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [(nothing, EventBeginDocument()),],  #475 (line in Coconut source)
        lambda: _transduce(_partial(_parse_step, settings), _no_text, (text[i:i + 65536] for i in range(0, len(text), 65536))),  #476 (line in Coconut source)
        lambda: [(nothing, EventEndDocument()),]))))  #477 (line in Coconut source)


# The encoding of some bytes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_events)  #473 (line in Coconut source)


_marks = [  #484 (line in Coconut source)
    (b"\0\0\xfe\xff", "utf-32-be"),  #485 (line in Coconut source)
    (b"\xff\xfe\0\0", "utf-32-le"),  #486 (line in Coconut source)
    (b"\xfe\xff", "utf-16-be"),  #487 (line in Coconut source)
    (b"\xff\xfe", "utf-16-le"),  #488 (line in Coconut source)
    (b"\xef\xbb\xbf", "utf-8")]  #489 (line in Coconut source)
_unmarked = {  #491 (line in Coconut source)
    b"\0\0\0<": "utf-32-be",  #492 (line in Coconut source)
    b"<\0\0\0": "utf-32-le",  #493 (line in Coconut source)
    b"\0<\0?": "utf-16-be",  #494 (line in Coconut source)
    b"<\0?\0": "utf-16-le"}  #495 (line in Coconut source)
_declared_encoding = _re.compile(br"""<\?xml[^>]*?\sencoding\s*=\s*["']([\w.:-]+)["']""")  #497 (line in Coconut source)


def _encoding_of(start: bytes) -> (_coconut.typing.Tuple[str, int]):  #500 (line in Coconut source)
    """The name of an encoding, and how many bytes to skip, from how a document starts."""  #501 (line in Coconut source)
    marked = [(name, len(mark)) for mark, name in _marks if start.startswith(mark)]  #502 (line in Coconut source)
    declared = _declared_encoding.match(start)  #503 (line in Coconut source)
    return (  #504 (line in Coconut source)
        marked[0] if marked  #505 (line in Coconut source)
        else (_unmarked[start[:4]], 0) if start[:4] in _unmarked  #506 (line in Coconut source)
        else (_known_encoding(declared[1].decode("ascii", "replace")), 0) if declared  #507 (line in Coconut source)
        else ("utf-8", 0))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoding_of)  #500 (line in Coconut source)


def _known_encoding(name: str) -> str:  #512 (line in Coconut source)
    try:  #513 (line in Coconut source)
# (bytes that say in ASCII that they're UTF-16 can't be)
        return name if "<".encode(name) == b"<" else "utf-8"  #515 (line in Coconut source)
    except (LookupError, UnicodeError):  #516 (line in Coconut source)
        return "utf-8"  #517 (line in Coconut source)


# Settings for writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known_encoding)  #512 (line in Coconut source)


if TYPE_CHECKING:  #523 (line in Coconut source)
    _AttrOrder = _coconut.TypeAliasType("_AttrOrder", '_coconut.typing.Callable[[Name, T.Mapping[Name, str]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Name, str])]]')  # type: _coconut.typing.TypeAlias  #523 (line in Coconut source)
else:  #523 (line in Coconut source)
    _AttrOrder = _coconut_type_alias('_AttrOrder', '_coconut.typing.Callable[[Name, T.Mapping[Name, str]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Name, str])]]', _coconut.globals())  #523 (line in Coconut source)



def _in_name_order(_: Name, attributes: T.Mapping[Name, str]) -> T.List[(_coconut.typing.Tuple[Name, str])]:  #526 (line in Coconut source)
    return sorted(attributes.items(), key=_coconut.operator.itemgetter((0)))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_name_order)  #526 (line in Coconut source)


class RenderSettings(_coconut.typing.NamedTuple("RenderSettings", [("rsPretty", 'bool'), ("rsNamespaces", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("rsAttrOrder", '_AttrOrder'), ("rsUseCDATA", '_coconut.typing.Callable[[Content], bool]'), ("rsXMLDeclaration", 'bool')])):  #529 (line in Coconut source)
    """
    data RenderSettings = RenderSettings {rsPretty :: Bool, rsNamespaces :: [(Text, Text)], rsAttrOrder :: Name -> Map Name Text -> [(Name, Text)], rsUseCDATA :: Content -> Bool, rsXMLDeclaration :: Bool}
    -- whether to put elements on lines of their own; prefixes and what
    --  namespaces they're for, to declare at the start; what order the
    --  attributes of a Text.XML element go in; what text to write as CDATA;
    --  and whether to start with <?xml ...?>
    """  #542 (line in Coconut source)


# Text from tokens:


# (written as they are, a \r would be read as a newline, and in an attribute, all of these as spaces)
    __slots__ = ()  #529 (line in Coconut source)
    _coconut_is_data = True  #529 (line in Coconut source)
    __match_args__ = ('rsPretty', 'rsNamespaces', 'rsAttrOrder', 'rsUseCDATA', 'rsXMLDeclaration')  #529 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #529 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #529 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #529 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #529 (line in Coconut source)
    def __eq__(self, other):  #529 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #529 (line in Coconut source)
    def __hash__(self):  #529 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #529 (line in Coconut source)
    if not TYPE_CHECKING:  #529 (line in Coconut source)
        rsPretty: bool  #529 (line in Coconut source)
        rsNamespaces: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #529 (line in Coconut source)
        rsAttrOrder: _AttrOrder  #529 (line in Coconut source)
        rsUseCDATA: _coconut.typing.Callable[[Content], bool]  #529 (line in Coconut source)
        rsXMLDeclaration: bool  #529 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #529 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #529 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #529 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #529 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #529 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rsPretty, rsNamespaces, rsAttrOrder, rsUseCDATA, rsXMLDeclaration,) = _coconut.data_field_getters(5)  #529 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #529 (line in Coconut source)
    def __new__(cls,  #529 (line in Coconut source)
        rsPretty: bool=False,  #530 (line in Coconut source)
        rsNamespaces: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=(),  #531 (line in Coconut source)
        rsAttrOrder: _AttrOrder=_in_name_order,  #532 (line in Coconut source)
        rsUseCDATA: _coconut.typing.Callable[[Content], bool]=const(False),  #533 (line in Coconut source)
        rsXMLDeclaration: bool=True):  #534 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rsPretty, rsNamespaces, rsAttrOrder, rsUseCDATA, rsXMLDeclaration))  #529 (line in Coconut source)
    if not TYPE_CHECKING:  #529 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #529 (line in Coconut source)
        _field_defaults = {"rsPretty": __new__.__defaults__[0], "rsNamespaces": __new__.__defaults__[1], "rsAttrOrder": __new__.__defaults__[2], "rsUseCDATA": __new__.__defaults__[3], "rsXMLDeclaration": __new__.__defaults__[4]}  #529 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rsPretty', 'rsNamespaces', 'rsAttrOrder', 'rsUseCDATA', 'rsXMLDeclaration'))  #529 (line in Coconut source)

_text_escapes = str.maketrans({"<": "&lt;", ">": "&gt;", "&": "&amp;", "\r": "&#13;"})  #549 (line in Coconut source)
_attribute_escapes = str.maketrans(  #550 (line in Coconut source)
    {"<": "&lt;", "&": "&amp;", '"': "&quot;", "\t": "&#9;", "\n": "&#10;", "\r": "&#13;"})  #551 (line in Coconut source)


def _render_name(name: _TName) -> str:  #555 (line in Coconut source)
    return f"{name[0]}:{name[1]}" if name[0] else name[1]  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_name)  #555 (line in Coconut source)


def _render_attributes(before: str, attributes: _coconut.typing.Iterable[_TAttribute]) -> str:  #558 (line in Coconut source)
    return "".join(  #558 (line in Coconut source)
        (f'{before}{_render_name(name)}="{"".join((_render_content(_attribute_escapes, content) for content in value))}"'  #559 (line in Coconut source)
        for name, value in attributes))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_attributes)  #558 (line in Coconut source)


if TYPE_CHECKING:  #564 (line in Coconut source)
    @_coconut_tco  #564 (line in Coconut source)
    def _render_content(escapes: T.Any, content: Content) -> str:  #564 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #564 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(escapes: T.Any, content: Content) -> None:  #564 (line in Coconut source)
        if _coconut.isinstance(content, _coconut.unhandled_data_type(ContentText, 1)[0] or ContentText) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentEntity, 1)[0] or ContentEntity):  #564 (line in Coconut source)
            pass  #564 (line in Coconut source)
        else:  #564 (line in Coconut source)
            _coconut.match_must_be_total(content)  #564 (line in Coconut source)

else:  #564 (line in Coconut source)
    @_coconut_tco  #564 (line in Coconut source)
    @_coconut_match_params('2 escapes, content', {"escapes": 'T.Any', "content": 'Content', "return": 'str'})  #565 (line in Coconut source)
    def _render_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #564 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #564 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #564 (line in Coconut source)

        if TYPE_CHECKING:  #564 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #564 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #564 (line in Coconut source)
        if not _coconut_match_check_2:  #566 (line in Coconut source)
            if TYPE_CHECKING:  #566 (line in Coconut source)
                _coconut_match_set_name_escapes = _coconut_sentinel  #566 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #566 (line in Coconut source)
                escapes = _coconut_sentinel  #566 (line in Coconut source)
                text = _coconut_sentinel  #566 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("escapes" not in _coconut_match_kwargs):  #566 (line in Coconut source)
                _coconut_match_set_name_escapes = _coconut_match_args[0]  #566 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #566 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, ContentText):  #566 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #566 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #566 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_34[0]  #566 (line in Coconut source)
                        if not _coconut_match_kwargs:  #566 (line in Coconut source)
                            _coconut_match_check_2 = True  #566 (line in Coconut source)
            if _coconut_match_check_2:  #566 (line in Coconut source)
                escapes = _coconut_match_set_name_escapes  #566 (line in Coconut source)
                text = _coconut_match_set_name_text  #566 (line in Coconut source)

                return _coconut_tail_call_of(text.translate)(escapes)  #566 (line in Coconut source)

        if not _coconut_match_check_2:  #567 (line in Coconut source)
            if TYPE_CHECKING:  #567 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #567 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #567 (line in Coconut source)
                name = _coconut_sentinel  #567 (line in Coconut source)
            if _coconut_match_args_len == 2:  #567 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #567 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, ContentEntity):  #567 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #567 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #567 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_36[0]  #567 (line in Coconut source)
                        if not _coconut_match_kwargs:  #567 (line in Coconut source)
                            _coconut_match_check_2 = True  #567 (line in Coconut source)
            if _coconut_match_check_2:  #567 (line in Coconut source)
                name = _coconut_match_set_name_name  #567 (line in Coconut source)

                return f"&{name};"  #567 (line in Coconut source)



        if _coconut_match_check_2 is False:  #564 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_content:', _coconut_match_args, _coconut_match_kwargs)  #564 (line in Coconut source)




if TYPE_CHECKING:  #570 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    def _render_token(token: Token) -> str:  #570 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #570 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(token: Token) -> None:  #570 (line in Coconut source)
        if _coconut.isinstance(token, TokenContent) or _coconut.isinstance(token, TokenBeginElement) or _coconut.isinstance(token, TokenEndElement) or _coconut.isinstance(token, TokenCDATA) or _coconut.isinstance(token, TokenComment) or _coconut.isinstance(token, TokenDoctype) or _coconut.isinstance(token, TokenXMLDeclaration):  #570 (line in Coconut source)
            pass  #570 (line in Coconut source)
        elif _coconut.isinstance(token, TokenInstruction):  #570 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = token[0]  #570 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Instruction, 2)[0] or Instruction):  #570 (line in Coconut source)
                pass  #570 (line in Coconut source)
            else:  #570 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #570 (line in Coconut source)
        else:  #570 (line in Coconut source)
            _coconut.match_must_be_total(token)  #570 (line in Coconut source)

else:  #570 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    @_coconut_match_params('1 token', {"token": 'Token', "return": 'str'})  #571 (line in Coconut source)
    def _render_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #570 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #570 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #570 (line in Coconut source)

        if TYPE_CHECKING:  #570 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #570 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #570 (line in Coconut source)
        if not _coconut_match_check_3:  #572 (line in Coconut source)
            if TYPE_CHECKING:  #572 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #572 (line in Coconut source)
                content = _coconut_sentinel  #572 (line in Coconut source)
            if _coconut_match_args_len == 1:  #572 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #572 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, TokenContent):  #572 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is TokenContent and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, TokenContent, 'TokenContent', 1)  #572 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #572 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_38[0]  #572 (line in Coconut source)
                        if not _coconut_match_kwargs:  #572 (line in Coconut source)
                            _coconut_match_check_3 = True  #572 (line in Coconut source)
            if _coconut_match_check_3:  #572 (line in Coconut source)
                content = _coconut_match_set_name_content  #572 (line in Coconut source)

                return _coconut_tail_call_of(_render_content)(_text_escapes, content)  #572 (line in Coconut source)

        if not _coconut_match_check_3:  #573 (line in Coconut source)
            if TYPE_CHECKING:  #573 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #573 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #573 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #573 (line in Coconut source)
                _coconut_match_set_name_closed = _coconut_sentinel  #573 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #573 (line in Coconut source)
                name = _coconut_sentinel  #573 (line in Coconut source)
                attributes = _coconut_sentinel  #573 (line in Coconut source)
                closed = _coconut_sentinel  #573 (line in Coconut source)
                indent = _coconut_sentinel  #573 (line in Coconut source)
            if _coconut_match_args_len == 1:  #573 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #573 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, TokenBeginElement):  #573 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is TokenBeginElement and _coconut.len(_coconut_match_temp_39) == 4 else _coconut_match_data_fields(_coconut_match_temp_39, TokenBeginElement, 'TokenBeginElement', 4)  #573 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #573 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_40[0]  #573 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_40[1]  #573 (line in Coconut source)
                        _coconut_match_set_name_closed = _coconut_match_temp_40[2]  #573 (line in Coconut source)
                        _coconut_match_set_name_indent = _coconut_match_temp_40[3]  #573 (line in Coconut source)
                        if not _coconut_match_kwargs:  #573 (line in Coconut source)
                            _coconut_match_check_3 = True  #573 (line in Coconut source)
            if _coconut_match_check_3:  #573 (line in Coconut source)
                name = _coconut_match_set_name_name  #573 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #573 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #573 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #573 (line in Coconut source)

                _coconut_where_unique_0 = list({key: (key, value) for key, value in reversed(attributes)}.values())[::-1] if len(  #576 (line in Coconut source)
                    {key for key, _ in attributes}  #577 (line in Coconut source)
                    ) < len(attributes) else attributes  #578 (line in Coconut source)
                _coconut_where_before_0 = " " if indent == 0 or len(_coconut_where_unique_0) < 3 else "\n" + " " * indent  #579 (line in Coconut source)
                return f"<{_render_name(name)}{_render_attributes(_coconut_where_before_0, _coconut_where_unique_0)}{'/>' if closed else '>'}"  #574 (line in Coconut source)


        if not _coconut_match_check_3:  #580 (line in Coconut source)
            if TYPE_CHECKING:  #580 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #580 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #580 (line in Coconut source)
                name = _coconut_sentinel  #580 (line in Coconut source)
            if _coconut_match_args_len == 1:  #580 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #580 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, TokenEndElement):  #580 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is TokenEndElement and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, TokenEndElement, 'TokenEndElement', 1)  #580 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #580 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_42[0]  #580 (line in Coconut source)
                        if not _coconut_match_kwargs:  #580 (line in Coconut source)
                            _coconut_match_check_3 = True  #580 (line in Coconut source)
            if _coconut_match_check_3:  #580 (line in Coconut source)
                name = _coconut_match_set_name_name  #580 (line in Coconut source)

                return f"</{_render_name(name)}>"  #580 (line in Coconut source)

        if not _coconut_match_check_3:  #581 (line in Coconut source)
            if TYPE_CHECKING:  #581 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #581 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #581 (line in Coconut source)
                text = _coconut_sentinel  #581 (line in Coconut source)
            if _coconut_match_args_len == 1:  #581 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #581 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, TokenCDATA):  #581 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is TokenCDATA and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, TokenCDATA, 'TokenCDATA', 1)  #581 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #581 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_44[0]  #581 (line in Coconut source)
                        if not _coconut_match_kwargs:  #581 (line in Coconut source)
                            _coconut_match_check_3 = True  #581 (line in Coconut source)
            if _coconut_match_check_3:  #581 (line in Coconut source)
                text = _coconut_match_set_name_text  #581 (line in Coconut source)

                return f"<![CDATA[{text.replace(']]>', ']]]]><![CDATA[>')}]]>"  #581 (line in Coconut source)

        if not _coconut_match_check_3:  #582 (line in Coconut source)
            if TYPE_CHECKING:  #582 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #582 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #582 (line in Coconut source)
                text = _coconut_sentinel  #582 (line in Coconut source)
            if _coconut_match_args_len == 1:  #582 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #582 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, TokenComment):  #582 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is TokenComment and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, TokenComment, 'TokenComment', 1)  #582 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #582 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_46[0]  #582 (line in Coconut source)
                        if not _coconut_match_kwargs:  #582 (line in Coconut source)
                            _coconut_match_check_3 = True  #582 (line in Coconut source)
            if _coconut_match_check_3:  #582 (line in Coconut source)
                text = _coconut_match_set_name_text  #582 (line in Coconut source)

                return f"<!--{text}-->"  #582 (line in Coconut source)

        if not _coconut_match_check_3:  #583 (line in Coconut source)
            if TYPE_CHECKING:  #583 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #583 (line in Coconut source)
                _coconut_match_set_name_target = _coconut_sentinel  #583 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #583 (line in Coconut source)
                target = _coconut_sentinel  #583 (line in Coconut source)
                text = _coconut_sentinel  #583 (line in Coconut source)
            if _coconut_match_args_len == 1:  #583 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #583 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, TokenInstruction):  #583 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is TokenInstruction and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, TokenInstruction, 'TokenInstruction', 1)  #583 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #583 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[0]  #583 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, Instruction):  #583 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Instruction, 'Instruction', 2)  # type: _coconut_matched_fields  #583 (line in Coconut source)
                            if _coconut_match_temp_50 is not None:  #583 (line in Coconut source)
                                _coconut_match_set_name_target = _coconut_match_temp_50[0]  #583 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_50[1]  #583 (line in Coconut source)
                                if not _coconut_match_kwargs:  #583 (line in Coconut source)
                                    _coconut_match_check_3 = True  #583 (line in Coconut source)
            if _coconut_match_check_3:  #583 (line in Coconut source)
                target = _coconut_match_set_name_target  #583 (line in Coconut source)
                text = _coconut_match_set_name_text  #583 (line in Coconut source)

                return f"<?{target} {text}?>"  #583 (line in Coconut source)

        if not _coconut_match_check_3:  #584 (line in Coconut source)
            if TYPE_CHECKING:  #584 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #584 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #584 (line in Coconut source)
                _coconut_match_set_name_external = _coconut_sentinel  #584 (line in Coconut source)
                name = _coconut_sentinel  #584 (line in Coconut source)
                external = _coconut_sentinel  #584 (line in Coconut source)
            if _coconut_match_args_len == 1:  #584 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #584 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, TokenDoctype):  #584 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is TokenDoctype and _coconut.len(_coconut_match_temp_51) == 3 else _coconut_match_data_fields(_coconut_match_temp_51, TokenDoctype, 'TokenDoctype', 3)  #584 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #584 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_52[0]  #584 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_52[1]  #584 (line in Coconut source)
                        if not _coconut_match_kwargs:  #584 (line in Coconut source)
                            _coconut_match_check_3 = True  #584 (line in Coconut source)
            if _coconut_match_check_3:  #584 (line in Coconut source)
                name = _coconut_match_set_name_name  #584 (line in Coconut source)
                external = _coconut_match_set_name_external  #584 (line in Coconut source)

                return f"<!DOCTYPE {name}{maybe('', _render_external, external)}>"  #584 (line in Coconut source)

        if not _coconut_match_check_3:  #585 (line in Coconut source)
            if TYPE_CHECKING:  #585 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #585 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #585 (line in Coconut source)
                attributes = _coconut_sentinel  #585 (line in Coconut source)
            if _coconut_match_args_len == 1:  #585 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #585 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, TokenXMLDeclaration):  #585 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is TokenXMLDeclaration and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, TokenXMLDeclaration, 'TokenXMLDeclaration', 1)  #585 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #585 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_54[0]  #585 (line in Coconut source)
                        if not _coconut_match_kwargs:  #585 (line in Coconut source)
                            _coconut_match_check_3 = True  #585 (line in Coconut source)
            if _coconut_match_check_3:  #585 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #585 (line in Coconut source)

                return f"<?xml{_render_attributes(' ', attributes)}?>"  #585 (line in Coconut source)



        if _coconut_match_check_3 is False:  #570 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_token:', _coconut_match_args, _coconut_match_kwargs)  #570 (line in Coconut source)




if TYPE_CHECKING:  #588 (line in Coconut source)
    def _render_external(external: ExternalID) -> str:  #588 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #588 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(external: ExternalID) -> None:  #588 (line in Coconut source)
        if _coconut.isinstance(external, _coconut.unhandled_data_type(SystemID, 1)[0] or SystemID) or _coconut.isinstance(external, _coconut.unhandled_data_type(PublicID, 2)[0] or PublicID):  #588 (line in Coconut source)
            pass  #588 (line in Coconut source)
        else:  #588 (line in Coconut source)
            _coconut.match_must_be_total(external)  #588 (line in Coconut source)

else:  #588 (line in Coconut source)
    @_coconut_match_params('1 external', {"external": 'ExternalID', "return": 'str'})  #588 (line in Coconut source)
    def _render_external(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #588 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #588 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #588 (line in Coconut source)

        if TYPE_CHECKING:  #588 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #588 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #588 (line in Coconut source)
        if not _coconut_match_check_4:  #590 (line in Coconut source)
            if TYPE_CHECKING:  #590 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_sentinel  #590 (line in Coconut source)
                uri = _coconut_sentinel  #590 (line in Coconut source)
            if _coconut_match_args_len == 1:  #590 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #590 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, SystemID):  #590 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, SystemID, 'SystemID', 1)  # type: _coconut_matched_fields  #590 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #590 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_56[0]  #590 (line in Coconut source)
                        if not _coconut_match_kwargs:  #590 (line in Coconut source)
                            _coconut_match_check_4 = True  #590 (line in Coconut source)
            if _coconut_match_check_4:  #590 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #590 (line in Coconut source)

                return f' SYSTEM "{uri}"'  #590 (line in Coconut source)

        if not _coconut_match_check_4:  #591 (line in Coconut source)
            if TYPE_CHECKING:  #591 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #591 (line in Coconut source)
                _coconut_match_set_name_public = _coconut_sentinel  #591 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_sentinel  #591 (line in Coconut source)
                public = _coconut_sentinel  #591 (line in Coconut source)
                uri = _coconut_sentinel  #591 (line in Coconut source)
            if _coconut_match_args_len == 1:  #591 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #591 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, PublicID):  #591 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, PublicID, 'PublicID', 2)  # type: _coconut_matched_fields  #591 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #591 (line in Coconut source)
                        _coconut_match_set_name_public = _coconut_match_temp_58[0]  #591 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_58[1]  #591 (line in Coconut source)
                        if not _coconut_match_kwargs:  #591 (line in Coconut source)
                            _coconut_match_check_4 = True  #591 (line in Coconut source)
            if _coconut_match_check_4:  #591 (line in Coconut source)
                public = _coconut_match_set_name_public  #591 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #591 (line in Coconut source)

                return f' PUBLIC "{public}" "{uri}"'  #591 (line in Coconut source)


# Tokens from events. The state is the namespaces of the elements that are open, how many there
# are, and an element that's about to begin, because if it ends right away it's written <a/>:



        if _coconut_match_check_4 is False:  #588 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_external:', _coconut_match_args, _coconut_match_kwargs)  #588 (line in Coconut source)




class _Writing(_coconut.typing.NamedTuple("_Writing", [("levels", 'T.Any'), ("depth", 'int'), ("beginning", '_coconut.typing.Optional[EventBeginElement]')])):  #598 (line in Coconut source)
    __slots__ = ()  #598 (line in Coconut source)
    _coconut_is_data = True  #598 (line in Coconut source)
    __match_args__ = ('levels', 'depth', 'beginning')  #598 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #598 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #598 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #598 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #598 (line in Coconut source)
    def __eq__(self, other):  #598 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #598 (line in Coconut source)
    def __hash__(self):  #598 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #598 (line in Coconut source)
    if not TYPE_CHECKING:  #598 (line in Coconut source)
        levels: T.Any  #598 (line in Coconut source)
        depth: int  #598 (line in Coconut source)
        beginning: _coconut.typing.Optional[EventBeginElement]  #598 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #598 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #598 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #598 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #598 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #598 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (levels, depth, beginning,) = _coconut.data_field_getters(3)  #598 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #598 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('levels', 'depth', 'beginning'))  #598 (line in Coconut source)


_no_writing = _Writing((), 0, None)  #601 (line in Coconut source)
_xml_declaration_token = TokenXMLDeclaration([  #602 (line in Coconut source)
    (("", "version"), [ContentText("1.0"),]),  #603 (line in Coconut source)
    (("", "encoding"), [ContentText("UTF-8"),])])  #604 (line in Coconut source)


@_coconut_tco  #608 (line in Coconut source)
def _render_event(settings: RenderSettings, state: _Writing, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Writing, T.List[str]]):  #608 (line in Coconut source)
    if state.beginning is None:  #609 (line in Coconut source)
        return _coconut_tail_call_of(_render_next)(settings, state, event)  #610 (line in Coconut source)
    closed = (isinstance)(event, EventEndElement) and event.name == state.beginning.name  #611 (line in Coconut source)
    token, level = _begin_token(settings, state, state.beginning, closed)  #612 (line in Coconut source)
    written = _render_token(token)  #613 (line in Coconut source)
    if closed:  #614 (line in Coconut source)
        return (state._replace(beginning=None), [written,])  #615 (line in Coconut source)
    new_state, following = _render_next(settings, _Writing((level, state.levels), state.depth + 1, None), event)  #616 (line in Coconut source)
    return (new_state, [written, *following])  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_event)  #608 (line in Coconut source)


if TYPE_CHECKING:  #620 (line in Coconut source)
    def _render_next(settings: RenderSettings, state: _Writing, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Writing, T.List[str]]):  #620 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #620 (line in Coconut source)
else:  #620 (line in Coconut source)
    @_coconut_match_params('0 settings, state, event', {"settings": 'RenderSettings', "state": '_Writing', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Writing, T.List[str]])'})  #620 (line in Coconut source)
    def _render_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #620 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #620 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #620 (line in Coconut source)

        if TYPE_CHECKING:  #620 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #620 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #620 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #620 (line in Coconut source)
        if not _coconut_match_check_5:  #622 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #622 (line in Coconut source)
            if TYPE_CHECKING:  #622 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #622 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_sentinel  #622 (line in Coconut source)
                state = _coconut_sentinel  #622 (line in Coconut source)
                event = _coconut_sentinel  #622 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("event" in _coconut_match_kwargs)):  #622 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #622 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("event")  #622 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, EventBeginElement):  #622 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_59  #622 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_60  #622 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #622 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #622 (line in Coconut source)
                        if not _coconut_match_kwargs:  #622 (line in Coconut source)
                            _coconut_match_check_5 = True  #622 (line in Coconut source)
            if _coconut_match_check_5:  #622 (line in Coconut source)
                state = _coconut_match_set_name_state  #622 (line in Coconut source)
                event = _coconut_match_set_name_event  #622 (line in Coconut source)

                return (state._replace(beginning=event), [])  #622 (line in Coconut source)

        if not _coconut_match_check_5:  #623 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #623 (line in Coconut source)
            if TYPE_CHECKING:  #623 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #623 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #623 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #623 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #623 (line in Coconut source)
                settings = _coconut_sentinel  #623 (line in Coconut source)
                state = _coconut_sentinel  #623 (line in Coconut source)
                content = _coconut_sentinel  #623 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #623 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #623 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #623 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2]  #623 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, EventContent):  #623 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #623 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #623 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_63[0]  #623 (line in Coconut source)
                        if not _coconut_match_kwargs:  #623 (line in Coconut source)
                            _coconut_match_check_5 = True  #623 (line in Coconut source)
            if _coconut_match_check_5:  #623 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #623 (line in Coconut source)
                state = _coconut_match_set_name_state  #623 (line in Coconut source)
                content = _coconut_match_set_name_content  #623 (line in Coconut source)

                _coconut_where_token_0 = TokenCDATA(content[0]) if settings.rsUseCDATA(content) else TokenContent(content)  #624 (line in Coconut source)
                return (state, [_render_token(_coconut_where_token_0),])  #623 (line in Coconut source)


        if not _coconut_match_check_5:  #625 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #625 (line in Coconut source)
            if TYPE_CHECKING:  #625 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #625 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #625 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #625 (line in Coconut source)
                state = _coconut_sentinel  #625 (line in Coconut source)
                name = _coconut_sentinel  #625 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #625 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #625 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2]  #625 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, EventEndElement):  #625 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #625 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #625 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_65[0]  #625 (line in Coconut source)
                        if not _coconut_match_kwargs:  #625 (line in Coconut source)
                            _coconut_match_check_5 = True  #625 (line in Coconut source)
            if _coconut_match_check_5:  #625 (line in Coconut source)
                state = _coconut_match_set_name_state  #625 (line in Coconut source)
                name = _coconut_match_set_name_name  #625 (line in Coconut source)

                level, outer = state.levels or (_top, ())  #626 (line in Coconut source)
                return (_Writing(outer, state.depth - 1, None), [_render_token(TokenEndElement(_from_name(level, name))),])  #627 (line in Coconut source)

        if not _coconut_match_check_5:  #628 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #628 (line in Coconut source)
            if TYPE_CHECKING:  #628 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #628 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #628 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #628 (line in Coconut source)
                state = _coconut_sentinel  #628 (line in Coconut source)
                text = _coconut_sentinel  #628 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #628 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #628 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2]  #628 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, EventComment):  #628 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #628 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #628 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_67[0]  #628 (line in Coconut source)
                        if not _coconut_match_kwargs:  #628 (line in Coconut source)
                            _coconut_match_check_5 = True  #628 (line in Coconut source)
            if _coconut_match_check_5:  #628 (line in Coconut source)
                state = _coconut_match_set_name_state  #628 (line in Coconut source)
                text = _coconut_match_set_name_text  #628 (line in Coconut source)

                return (state, [_render_token(TokenComment(text)),])  #628 (line in Coconut source)

        if not _coconut_match_check_5:  #629 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #629 (line in Coconut source)
            if TYPE_CHECKING:  #629 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #629 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #629 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #629 (line in Coconut source)
                state = _coconut_sentinel  #629 (line in Coconut source)
                text = _coconut_sentinel  #629 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #629 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #629 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2]  #629 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, EventCDATA):  #629 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #629 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #629 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_69[0]  #629 (line in Coconut source)
                        if not _coconut_match_kwargs:  #629 (line in Coconut source)
                            _coconut_match_check_5 = True  #629 (line in Coconut source)
            if _coconut_match_check_5:  #629 (line in Coconut source)
                state = _coconut_match_set_name_state  #629 (line in Coconut source)
                text = _coconut_match_set_name_text  #629 (line in Coconut source)

                return (state, [_render_token(TokenCDATA(text)),])  #629 (line in Coconut source)

        if not _coconut_match_check_5:  #630 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #630 (line in Coconut source)
            if TYPE_CHECKING:  #630 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #630 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #630 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut_sentinel  #630 (line in Coconut source)
                state = _coconut_sentinel  #630 (line in Coconut source)
                instruction = _coconut_sentinel  #630 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #630 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #630 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[2]  #630 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, EventInstruction):  #630 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #630 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #630 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_71[0]  #630 (line in Coconut source)
                        if not _coconut_match_kwargs:  #630 (line in Coconut source)
                            _coconut_match_check_5 = True  #630 (line in Coconut source)
            if _coconut_match_check_5:  #630 (line in Coconut source)
                state = _coconut_match_set_name_state  #630 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #630 (line in Coconut source)

                return (state, [_render_token(TokenInstruction(instruction)),])  #630 (line in Coconut source)

        if not _coconut_match_check_5:  #631 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #631 (line in Coconut source)
            if TYPE_CHECKING:  #631 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #631 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #631 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #631 (line in Coconut source)
                _coconut_match_set_name_external = _coconut_sentinel  #631 (line in Coconut source)
                state = _coconut_sentinel  #631 (line in Coconut source)
                name = _coconut_sentinel  #631 (line in Coconut source)
                external = _coconut_sentinel  #631 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #631 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #631 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2]  #631 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, EventBeginDoctype):  #631 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, EventBeginDoctype, 'EventBeginDoctype', 2)  # type: _coconut_matched_fields  #631 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #631 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_73[0]  #631 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_73[1]  #631 (line in Coconut source)
                        if not _coconut_match_kwargs:  #631 (line in Coconut source)
                            _coconut_match_check_5 = True  #631 (line in Coconut source)
            if _coconut_match_check_5:  #631 (line in Coconut source)
                state = _coconut_match_set_name_state  #631 (line in Coconut source)
                name = _coconut_match_set_name_name  #631 (line in Coconut source)
                external = _coconut_match_set_name_external  #631 (line in Coconut source)

                return (state, [_render_token(TokenDoctype(name, external, [])),])  #631 (line in Coconut source)

        if not _coconut_match_check_5:  #632 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #632 (line in Coconut source)
            if TYPE_CHECKING:  #632 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #632 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #632 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #632 (line in Coconut source)
                settings = _coconut_sentinel  #632 (line in Coconut source)
                state = _coconut_sentinel  #632 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #632 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #632 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #632 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2]  #632 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, EventBeginDocument):  #632 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #632 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #632 (line in Coconut source)
                        if not _coconut_match_kwargs:  #632 (line in Coconut source)
                            _coconut_match_check_5 = True  #632 (line in Coconut source)
            if _coconut_match_check_5:  #632 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #632 (line in Coconut source)
                state = _coconut_match_set_name_state  #632 (line in Coconut source)

                return (state, [_render_token(_xml_declaration_token),] if settings.rsXMLDeclaration else [])  #633 (line in Coconut source)

        if not _coconut_match_check_5:  #634 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #634 (line in Coconut source)
            if TYPE_CHECKING:  #634 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #634 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #634 (line in Coconut source)
                state = _coconut_sentinel  #634 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #634 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #634 (line in Coconut source)
                if not _coconut_match_kwargs:  #634 (line in Coconut source)
                    _coconut_match_check_5 = True  #634 (line in Coconut source)
            if _coconut_match_check_5:  #634 (line in Coconut source)
                state = _coconut_match_set_name_state  #634 (line in Coconut source)

                return (state, [])  #634 (line in Coconut source)


# (here, a level's prefixes are from namespaces to prefixes)



        if _coconut_match_check_5 is False:  #620 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_next:', _coconut_match_args, _coconut_match_kwargs)  #620 (line in Coconut source)




def _from_name(level: _Level, name: Name) -> _TName:  #640 (line in Coconut source)
    """How to write the name of an element whose namespace has been declared."""  #641 (line in Coconut source)
    local, namespace = name.nameLocalName, name.nameNamespace  #642 (line in Coconut source)
    if namespace == Just(_XML_NAMESPACE):  #643 (line in Coconut source)
        return ("xml", local)  #644 (line in Coconut source)
    if (isinstance)(namespace, Just) and namespace != level.default:  #645 (line in Coconut source)
        return (level.prefixes[namespace.x], local)  #646 (line in Coconut source)
    return ("", local)  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_name)  #640 (line in Coconut source)


def _begin_token(settings: RenderSettings, state: _Writing, event: EventBeginElement, closed: bool) -> (_coconut.typing.Tuple[Token, _Level]):  #650 (line in Coconut source)
    outer = state.levels[0] if state.levels else _top  #651 (line in Coconut source)
    own_level, name, own = _begin_name(outer, event.name)  #652 (line in Coconut source)
    unique = list({key: (key, value) for key, value in reversed(event.attributes)}.items())  #653 (line in Coconut source)
    level, attributes = reduce(_add_attribute, [attribute for _, attribute in unique], (own_level, own))  #654 (line in Coconut source)
    present = {key for key, _ in attributes}  #655 (line in Coconut source)
# (the settings' namespaces are declared by the root)
    added = [] if state.levels else [  #657 (line in Coconut source)
        (prefix, uri) for prefix, uri in settings.rsNamespaces if ("xmlns", prefix) not in present]  #658 (line in Coconut source)
    declared: T.List[_TAttribute] = [(("xmlns", prefix), [ContentText(uri),]) for prefix, uri in added]  #660 (line in Coconut source)
    return (  #661 (line in Coconut source)
        TokenBeginElement(  #662 (line in Coconut source)
            name,  #663 (line in Coconut source)
            declared + attributes,  #664 (line in Coconut source)
            closed,  #665 (line in Coconut source)
            2 + 4 * state.depth if settings.rsPretty else 0),  #666 (line in Coconut source)
        level._replace(prefixes={**{uri: prefix for prefix, uri in added}, **level.prefixes}) if added else level)  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin_token)  #650 (line in Coconut source)


def _begin_name(level: _Level, name: Name) -> (_coconut.typing.Tuple[_Level, _TName, T.List[_TAttribute]]):  #672 (line in Coconut source)
    """How to write an element's name, and what that has to declare."""  #673 (line in Coconut source)
    local, namespace, prefix = name.nameLocalName, name.nameNamespace, name.namePrefix  #674 (line in Coconut source)
    if namespace == Just(_XML_NAMESPACE):  #675 (line in Coconut source)
        return (level, ("xml", local), [])  #676 (line in Coconut source)
    if namespace == level.default:  #677 (line in Coconut source)
        return (level, ("", local), [])  #678 (line in Coconut source)
    if not (isinstance)(namespace, Just):  #679 (line in Coconut source)
        return (level._replace(default=nothing), ("", local), [(("", "xmlns"), []),])  #680 (line in Coconut source)
    uri = namespace.x  #681 (line in Coconut source)
    if not (isinstance)(prefix, Just):  #682 (line in Coconut source)
        return (level._replace(default=namespace), ("", local), [(("", "xmlns"), [ContentText(uri),]),])  #683 (line in Coconut source)
    if level.prefixes.get(uri) == prefix.x:  #684 (line in Coconut source)
        return (level, (prefix.x, local), [])  #685 (line in Coconut source)
    return (  #686 (line in Coconut source)
        level._replace(prefixes={**level.prefixes, uri: prefix.x}),  #687 (line in Coconut source)
        (prefix.x, local),  #688 (line in Coconut source)
        [(("xmlns", prefix.x), [ContentText(uri),]),])  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin_name)  #672 (line in Coconut source)


def _add_attribute(  #693 (line in Coconut source)
    at: (_coconut.typing.Tuple[_Level, T.List[_TAttribute]]), attribute: (_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])) -> (  #694 (line in Coconut source)
    _coconut.typing.Tuple[_Level, T.List[_TAttribute]]):  #695 (line in Coconut source)
    """Puts an attribute before the others, and what it has to declare before that."""  #696 (line in Coconut source)
    (level, attributes), (name, value) = at, attribute  #697 (line in Coconut source)
    if not (isinstance)(name.nameNamespace, Just):  #698 (line in Coconut source)
        return (level, [(_split_name(name.nameLocalName), list(value)), *attributes])  #699 (line in Coconut source)
    uri = name.nameNamespace.x  #700 (line in Coconut source)
    if uri == _XML_NAMESPACE:  #701 (line in Coconut source)
        return (level, [(("xml", name.nameLocalName), list(value)), *attributes])  #702 (line in Coconut source)
    if uri in level.prefixes:  #703 (line in Coconut source)
        return (level, [((level.prefixes[uri], name.nameLocalName), list(value)), *attributes])  #704 (line in Coconut source)
    prefix = _unused(maybe("ns", ident, name.namePrefix), set(level.prefixes.values()))  #705 (line in Coconut source)
    return (  #706 (line in Coconut source)
        level._replace(prefixes={**level.prefixes, uri: prefix}),  #707 (line in Coconut source)
        [(("xmlns", prefix), [ContentText(uri),]), ((prefix, name.nameLocalName), list(value)), *attributes])  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_attribute)  #693 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def _unused(prefix: str, used: T.Set[str]) -> str:  #712 (line in Coconut source)
    while True:  #712 (line in Coconut source)
        if prefix in used:  #712 (line in Coconut source)
            try:  #712 (line in Coconut source)
                _coconut_tre_check_0 = _unused is _coconut_recursive_func_2  #712 (line in Coconut source)
            except _coconut.NameError:  #712 (line in Coconut source)
                _coconut_tre_check_0 = False  #712 (line in Coconut source)
            if _coconut_tre_check_0:  #712 (line in Coconut source)
                (prefix, used,) = (prefix + "_", used,)  #712 (line in Coconut source)
                continue  #712 (line in Coconut source)
            else:  #712 (line in Coconut source)
                return _coconut_tail_call_of(_unused)(prefix + "_", used)  #712 (line in Coconut source)
        return prefix  #712 (line in Coconut source)
        return None  #712 (line in Coconut source)






_coconut_recursive_func_2 = _unused  #712 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unused)  #712 (line in Coconut source)


class _Layout(_coconut.typing.NamedTuple("_Layout", [("level", 'int'), ("beginning", '_coconut.typing.Optional[EventBeginElement]'), ("contents", 'T.Tuple[Content, ...]')])):  #719 (line in Coconut source)
    __slots__ = ()  #719 (line in Coconut source)
    _coconut_is_data = True  #719 (line in Coconut source)
    __match_args__ = ('level', 'beginning', 'contents')  #719 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #719 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #719 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #719 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #719 (line in Coconut source)
    def __eq__(self, other):  #719 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #719 (line in Coconut source)
    def __hash__(self):  #719 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #719 (line in Coconut source)
    if not TYPE_CHECKING:  #719 (line in Coconut source)
        level: int  #719 (line in Coconut source)
        beginning: _coconut.typing.Optional[EventBeginElement]  #719 (line in Coconut source)
        contents: T.Tuple[Content, ...]  #719 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #719 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #719 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #719 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #719 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #719 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, beginning, contents,) = _coconut.data_field_getters(3)  #719 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #719 (line in Coconut source)
    def __new__(cls, level: int, beginning: _coconut.typing.Optional[EventBeginElement]=None, contents: T.Tuple[Content, ...]=()):  #719 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (level, beginning, contents))  #719 (line in Coconut source)
    if not TYPE_CHECKING:  #719 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #719 (line in Coconut source)
        _field_defaults = {"beginning": __new__.__defaults__[0], "contents": __new__.__defaults__[1]}  #719 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'beginning', 'contents'))  #719 (line in Coconut source)


_no_layout = _Layout(0)  #722 (line in Coconut source)
_newline = EventContent(ContentText("\n"))  #723 (line in Coconut source)


def _indented(level: int, events: _coconut.typing.Sequence[Event]) -> T.List[Event]:  #726 (line in Coconut source)
    return [EventContent(ContentText("    " * level)), *events, _newline]  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #726 (line in Coconut source)


def _words(text: str) -> str:  #731 (line in Coconut source)
    return " ".join(text.split())  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #731 (line in Coconut source)


if TYPE_CHECKING:  #734 (line in Coconut source)
    def _tidied(content: Content) -> T.List[Event]:  #734 (line in Coconut source)
        """Text with its spaces and newlines each as one space, unless there's nothing else."""  #734 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #734 (line in Coconut source)
else:  #734 (line in Coconut source)
    @_coconut_match_params('0 content', {"content": 'Content', "return": 'T.List[Event]'})  #734 (line in Coconut source)
    def _tidied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #734 (line in Coconut source)
        """Text with its spaces and newlines each as one space, unless there's nothing else."""  #734 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #734 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #734 (line in Coconut source)

        if TYPE_CHECKING:  #734 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #734 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #734 (line in Coconut source)
        if not _coconut_match_check_6:  #737 (line in Coconut source)
            if TYPE_CHECKING:  #737 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #737 (line in Coconut source)
                text = _coconut_sentinel  #737 (line in Coconut source)
            if _coconut_match_args_len == 1:  #737 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #737 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, ContentText):  #737 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #737 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #737 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_77[0]  #737 (line in Coconut source)
                        if not _coconut_match_kwargs:  #737 (line in Coconut source)
                            _coconut_match_check_6 = True  #737 (line in Coconut source)
            if _coconut_match_check_6:  #737 (line in Coconut source)
                text = _coconut_match_set_name_text  #737 (line in Coconut source)

                return [EventContent(ContentText(words)) for words in [_words(text),] if words]  #737 (line in Coconut source)

        if not _coconut_match_check_6:  #738 (line in Coconut source)
            if TYPE_CHECKING:  #738 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #738 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #738 (line in Coconut source)
                content = _coconut_sentinel  #738 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("content" in _coconut_match_kwargs)):  #738 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("content")  #738 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_78  #738 (line in Coconut source)
                if not _coconut_match_kwargs:  #738 (line in Coconut source)
                    _coconut_match_check_6 = True  #738 (line in Coconut source)
            if _coconut_match_check_6:  #738 (line in Coconut source)
                content = _coconut_match_set_name_content  #738 (line in Coconut source)

                return [EventContent(content),]  #738 (line in Coconut source)



        if _coconut_match_check_6 is False:  #734 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tidied:', _coconut_match_args, _coconut_match_kwargs)  #734 (line in Coconut source)




if TYPE_CHECKING:  #741 (line in Coconut source)
    @_coconut_tco  #741 (line in Coconut source)
    def _prettify(state: _Layout, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Layout, T.List[Event]]):  #741 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #741 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_5(state: _Layout, event: _coconut.typing.Optional[Event]) -> None:  #741 (line in Coconut source)
        if _coconut.isinstance(state, _Layout):  #741 (line in Coconut source)
            pass  #741 (line in Coconut source)
        else:  #741 (line in Coconut source)
            _coconut.match_must_be_total(state)  #741 (line in Coconut source)

else:  #741 (line in Coconut source)
    @_coconut_tco  #741 (line in Coconut source)
    @_coconut_match_params('0 state, event', {"state": '_Layout', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Layout, T.List[Event]])'})  #742 (line in Coconut source)
    def _prettify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #741 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #741 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #741 (line in Coconut source)

        if TYPE_CHECKING:  #741 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #741 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #741 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #741 (line in Coconut source)
        if not _coconut_match_check_7:  #743 (line in Coconut source)
            if TYPE_CHECKING:  #743 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #743 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #743 (line in Coconut source)
                state = _coconut_sentinel  #743 (line in Coconut source)
                content = _coconut_sentinel  #743 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #743 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #743 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1]  #743 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, EventContent):  #743 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #743 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #743 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_80[0]  #743 (line in Coconut source)
                        if not _coconut_match_kwargs:  #743 (line in Coconut source)
                            _coconut_match_check_7 = True  #743 (line in Coconut source)
            if _coconut_match_check_7:  #743 (line in Coconut source)
                state = _coconut_match_set_name_state  #743 (line in Coconut source)
                content = _coconut_match_set_name_content  #743 (line in Coconut source)
                if state.beginning is None:  #743 (line in Coconut source)

                    return (state._replace(contents=(*state.contents, content)), [])  #744 (line in Coconut source)
                else:  #743 (line in Coconut source)
                    _coconut_match_check_7 = False  #743 (line in Coconut source)

        if not _coconut_match_check_7:  #746 (line in Coconut source)
            if TYPE_CHECKING:  #746 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #746 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #746 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #746 (line in Coconut source)
                state = _coconut_sentinel  #746 (line in Coconut source)
                text = _coconut_sentinel  #746 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #746 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #746 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[1]  #746 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, EventCDATA):  #746 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #746 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #746 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_82[0]  #746 (line in Coconut source)
                        if not _coconut_match_kwargs:  #746 (line in Coconut source)
                            _coconut_match_check_7 = True  #746 (line in Coconut source)
            if _coconut_match_check_7:  #746 (line in Coconut source)
                state = _coconut_match_set_name_state  #746 (line in Coconut source)
                text = _coconut_match_set_name_text  #746 (line in Coconut source)
                if state.beginning is None:  #746 (line in Coconut source)

                    return (state._replace(contents=(*state.contents, ContentText(text))), [])  #747 (line in Coconut source)
                else:  #746 (line in Coconut source)
                    _coconut_match_check_7 = False  #746 (line in Coconut source)

        if not _coconut_match_check_7:  #748 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #748 (line in Coconut source)
            if TYPE_CHECKING:  #748 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #748 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #748 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_sentinel  #748 (line in Coconut source)
                state = _coconut_sentinel  #748 (line in Coconut source)
                event = _coconut_sentinel  #748 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #748 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #748 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #748 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_83  #748 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_84  #748 (line in Coconut source)
                if not _coconut_match_kwargs:  #748 (line in Coconut source)
                    _coconut_match_check_7 = True  #748 (line in Coconut source)
            if _coconut_match_check_7:  #748 (line in Coconut source)
                state = _coconut_match_set_name_state  #748 (line in Coconut source)
                event = _coconut_match_set_name_event  #748 (line in Coconut source)
                if state.contents:  #748 (line in Coconut source)

                    _coconut_where_tidied_0 = [tidy for content in state.contents for tidy in _tidied(content)]  #749 (line in Coconut source)
                    _coconut_where_new_state_0, _coconut_where_events_0 = _prettify_next(state.level, event)  #750 (line in Coconut source)
                    return (_coconut_where_new_state_0, [*(_indented(state.level, _coconut_where_tidied_0) if _coconut_where_tidied_0 else []), *_coconut_where_events_0])  #748 (line in Coconut source)

                else:  #748 (line in Coconut source)
                    _coconut_match_check_7 = False  #748 (line in Coconut source)

        if not _coconut_match_check_7:  #751 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #751 (line in Coconut source)
            if TYPE_CHECKING:  #751 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #751 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #751 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_sentinel  #751 (line in Coconut source)
                level = _coconut_sentinel  #751 (line in Coconut source)
                event = _coconut_sentinel  #751 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #751 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0]  #751 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #751 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, _Layout):  #751 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_temp_85 if _coconut_type(_coconut_match_temp_85) is _Layout and _coconut.len(_coconut_match_temp_85) == 3 else _coconut_match_data_fields(_coconut_match_temp_85, _Layout, '_Layout', 3)  #751 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_86  #751 (line in Coconut source)
                    if (_coconut_match_temp_87 is not None) and (_coconut_match_temp_87[1] is None):  #751 (line in Coconut source)
                        _coconut_match_set_name_level = _coconut_match_temp_87[0]  #751 (line in Coconut source)
                        if not _coconut_match_kwargs:  #751 (line in Coconut source)
                            _coconut_match_check_7 = True  #751 (line in Coconut source)
            if _coconut_match_check_7:  #751 (line in Coconut source)
                level = _coconut_match_set_name_level  #751 (line in Coconut source)
                event = _coconut_match_set_name_event  #751 (line in Coconut source)

                return _coconut_tail_call_of(_prettify_next)(level, event)  #751 (line in Coconut source)

        if not _coconut_match_check_7:  #752 (line in Coconut source)
            if not TYPE_CHECKING:  #752 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], _Layout)) if 1 <= _coconut_match_args_len <= 2 else False  #752 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #752 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #752 (line in Coconut source)
                if TYPE_CHECKING:  #752 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #752 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_sentinel  #752 (line in Coconut source)
                    _coconut_match_set_name_beginning = _coconut_sentinel  #752 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_sentinel  #752 (line in Coconut source)
                    level = _coconut_sentinel  #752 (line in Coconut source)
                    beginning = _coconut_sentinel  #752 (line in Coconut source)
                    event = _coconut_sentinel  #752 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #752 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[0]  #752 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #752 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_88, _Layout)) and (_coconut.isinstance(_coconut_match_temp_89, EventEndElement)):  #752 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is _Layout and _coconut.len(_coconut_match_temp_88) == 3 else _coconut_match_data_fields(_coconut_match_temp_88, _Layout, '_Layout', 3)  #752 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_89  #752 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_89, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #752 (line in Coconut source)
                        if (_coconut_match_temp_90 is not None) and (_coconut_match_temp_91 is not None):  #752 (line in Coconut source)
                            _coconut_match_set_name_level = _coconut_match_temp_90[0]  #752 (line in Coconut source)
                            _coconut_match_set_name_beginning = _coconut_match_temp_90[1]  #752 (line in Coconut source)
                            if not _coconut_match_kwargs:  #752 (line in Coconut source)
                                _coconut_match_check_7 = True  #752 (line in Coconut source)
                if _coconut_match_check_7:  #752 (line in Coconut source)
                    level = _coconut_match_set_name_level  #752 (line in Coconut source)
                    beginning = _coconut_match_set_name_beginning  #752 (line in Coconut source)
                    event = _coconut_match_set_name_event  #752 (line in Coconut source)

                    return (_Layout(level), _indented(level, [beginning, event]))  #753 (line in Coconut source)

        if not _coconut_match_check_7:  #754 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #754 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #754 (line in Coconut source)
                if TYPE_CHECKING:  #754 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #754 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_sentinel  #754 (line in Coconut source)
                    _coconut_match_set_name_beginning = _coconut_sentinel  #754 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_sentinel  #754 (line in Coconut source)
                    level = _coconut_sentinel  #754 (line in Coconut source)
                    beginning = _coconut_sentinel  #754 (line in Coconut source)
                    event = _coconut_sentinel  #754 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #754 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0]  #754 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #754 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_92, _Layout):  #754 (line in Coconut source)
                        _coconut_match_temp_94 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is _Layout and _coconut.len(_coconut_match_temp_92) == 3 else _coconut_match_data_fields(_coconut_match_temp_92, _Layout, '_Layout', 3)  #754 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_93  #754 (line in Coconut source)
                        if _coconut_match_temp_94 is not None:  #754 (line in Coconut source)
                            _coconut_match_set_name_level = _coconut_match_temp_94[0]  #754 (line in Coconut source)
                            _coconut_match_set_name_beginning = _coconut_match_temp_94[1]  #754 (line in Coconut source)
                            if not _coconut_match_kwargs:  #754 (line in Coconut source)
                                _coconut_match_check_7 = True  #754 (line in Coconut source)
                if _coconut_match_check_7:  #754 (line in Coconut source)
                    level = _coconut_match_set_name_level  #754 (line in Coconut source)
                    beginning = _coconut_match_set_name_beginning  #754 (line in Coconut source)
                    event = _coconut_match_set_name_event  #754 (line in Coconut source)

                    _coconut_where_new_state_1, _coconut_where_events_1 = _prettify(_Layout(level + 1), event)  #755 (line in Coconut source)


                    return (_coconut_where_new_state_1, [*_indented(level, [beginning,]), *_coconut_where_events_1])  #754 (line in Coconut source)


        if _coconut_match_check_7 is False:  #741 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prettify:', _coconut_match_args, _coconut_match_kwargs)  #741 (line in Coconut source)




if TYPE_CHECKING:  #758 (line in Coconut source)
    def _prettify_next(level: int, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Layout, T.List[Event]]):  #758 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #758 (line in Coconut source)
else:  #758 (line in Coconut source)
    @_coconut_match_params('0 level, event', {"level": 'int', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Layout, T.List[Event]])'})  #758 (line in Coconut source)
    def _prettify_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #758 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #758 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #758 (line in Coconut source)

        if TYPE_CHECKING:  #758 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #758 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #758 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #758 (line in Coconut source)
        if not _coconut_match_check_8:  #760 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #760 (line in Coconut source)
            if TYPE_CHECKING:  #760 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #760 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_sentinel  #760 (line in Coconut source)
                level = _coconut_sentinel  #760 (line in Coconut source)
                event = _coconut_sentinel  #760 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #760 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #760 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #760 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, EventBeginElement):  #760 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_95  #760 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_96  #760 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_fields(_coconut_match_temp_96, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #760 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #760 (line in Coconut source)
                        if not _coconut_match_kwargs:  #760 (line in Coconut source)
                            _coconut_match_check_8 = True  #760 (line in Coconut source)
            if _coconut_match_check_8:  #760 (line in Coconut source)
                level = _coconut_match_set_name_level  #760 (line in Coconut source)
                event = _coconut_match_set_name_event  #760 (line in Coconut source)

                return (_Layout(level, event), [])  #760 (line in Coconut source)

        if not _coconut_match_check_8:  #761 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #761 (line in Coconut source)
            if TYPE_CHECKING:  #761 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #761 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #761 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_sentinel  #761 (line in Coconut source)
                level = _coconut_sentinel  #761 (line in Coconut source)
                event = _coconut_sentinel  #761 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #761 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #761 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #761 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, EventEndElement):  #761 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_98  #761 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_99  #761 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_99, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #761 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #761 (line in Coconut source)
                        if not _coconut_match_kwargs:  #761 (line in Coconut source)
                            _coconut_match_check_8 = True  #761 (line in Coconut source)
            if _coconut_match_check_8:  #761 (line in Coconut source)
                level = _coconut_match_set_name_level  #761 (line in Coconut source)
                event = _coconut_match_set_name_event  #761 (line in Coconut source)

                _coconut_where_outer_0 = max(0, level - 1)  #762 (line in Coconut source)
                return (_Layout(_coconut_where_outer_0), _indented(_coconut_where_outer_0, [event,]))  #761 (line in Coconut source)


        if not _coconut_match_check_8:  #763 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #763 (line in Coconut source)
            if TYPE_CHECKING:  #763 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #763 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #763 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_sentinel  #763 (line in Coconut source)
                level = _coconut_sentinel  #763 (line in Coconut source)
                event = _coconut_sentinel  #763 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #763 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #763 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #763 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, EventInstruction):  #763 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_101  #763 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_102  #763 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_fields(_coconut_match_temp_102, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #763 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #763 (line in Coconut source)
                        if not _coconut_match_kwargs:  #763 (line in Coconut source)
                            _coconut_match_check_8 = True  #763 (line in Coconut source)
            if _coconut_match_check_8:  #763 (line in Coconut source)
                level = _coconut_match_set_name_level  #763 (line in Coconut source)
                event = _coconut_match_set_name_event  #763 (line in Coconut source)

                return (_Layout(level), _indented(level, [event,]))  #763 (line in Coconut source)

        if not _coconut_match_check_8:  #764 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #764 (line in Coconut source)
            if TYPE_CHECKING:  #764 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #764 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #764 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #764 (line in Coconut source)
                level = _coconut_sentinel  #764 (line in Coconut source)
                text = _coconut_sentinel  #764 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("level" not in _coconut_match_kwargs):  #764 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #764 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1]  #764 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, EventComment):  #764 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_fields(_coconut_match_temp_104, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #764 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #764 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_105[0]  #764 (line in Coconut source)
                        if not _coconut_match_kwargs:  #764 (line in Coconut source)
                            _coconut_match_check_8 = True  #764 (line in Coconut source)
            if _coconut_match_check_8:  #764 (line in Coconut source)
                level = _coconut_match_set_name_level  #764 (line in Coconut source)
                text = _coconut_match_set_name_text  #764 (line in Coconut source)

                return (_Layout(level), _indented(level, [EventComment(f" {_words(text)} "),]))  #764 (line in Coconut source)

        if not _coconut_match_check_8:  #765 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #765 (line in Coconut source)
            if TYPE_CHECKING:  #765 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #765 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #765 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_sentinel  #765 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_sentinel  #765 (line in Coconut source)
                level = _coconut_sentinel  #765 (line in Coconut source)
                event = _coconut_sentinel  #765 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #765 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #765 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #765 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_107  #765 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_106  #765 (line in Coconut source)
                if not _coconut_match_kwargs:  #765 (line in Coconut source)
                    _coconut_match_check_8 = True  #765 (line in Coconut source)
            if _coconut_match_check_8:  #765 (line in Coconut source)
                _coconut_match_check_8 = False  #765 (line in Coconut source)
                if not _coconut_match_check_8:  #765 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_106, EventBeginDocument):  #765 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_match_fields(_coconut_match_temp_106, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #765 (line in Coconut source)
                        if _coconut_match_temp_108 is not None:  #765 (line in Coconut source)
                            _coconut_match_check_8 = True  #765 (line in Coconut source)

                if not _coconut_match_check_8:  #765 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_temp_106  #765 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_109, EventEndDoctype):  #765 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_match_fields(_coconut_match_temp_109, EventEndDoctype, 'EventEndDoctype', 0)  # type: _coconut_matched_fields  #765 (line in Coconut source)
                        if _coconut_match_temp_110 is not None:  #765 (line in Coconut source)
                            _coconut_match_check_8 = True  #765 (line in Coconut source)


            if _coconut_match_check_8:  #765 (line in Coconut source)
                level = _coconut_match_set_name_level  #765 (line in Coconut source)
                event = _coconut_match_set_name_event  #765 (line in Coconut source)

                return (_Layout(level), [event, _newline])  #765 (line in Coconut source)

        if not _coconut_match_check_8:  #766 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #766 (line in Coconut source)
            if TYPE_CHECKING:  #766 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #766 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #766 (line in Coconut source)
                level = _coconut_sentinel  #766 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("level" not in _coconut_match_kwargs):  #766 (line in Coconut source)
                if _coconut_match_args[1] is None:  #766 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[0]  #766 (line in Coconut source)
                    if not _coconut_match_kwargs:  #766 (line in Coconut source)
                        _coconut_match_check_8 = True  #766 (line in Coconut source)
            if _coconut_match_check_8:  #766 (line in Coconut source)
                level = _coconut_match_set_name_level  #766 (line in Coconut source)

                return (_Layout(level), [])  #766 (line in Coconut source)

        if not _coconut_match_check_8:  #767 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #767 (line in Coconut source)
            if TYPE_CHECKING:  #767 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #767 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #767 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_sentinel  #767 (line in Coconut source)
                level = _coconut_sentinel  #767 (line in Coconut source)
                event = _coconut_sentinel  #767 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #767 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #767 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #767 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_111  #767 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_112  #767 (line in Coconut source)
                if not _coconut_match_kwargs:  #767 (line in Coconut source)
                    _coconut_match_check_8 = True  #767 (line in Coconut source)
            if _coconut_match_check_8:  #767 (line in Coconut source)
                level = _coconut_match_set_name_level  #767 (line in Coconut source)
                event = _coconut_match_set_name_event  #767 (line in Coconut source)

                return (_Layout(level), [event,])  #767 (line in Coconut source)



        if _coconut_match_check_8 is False:  #758 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prettify_next:', _coconut_match_args, _coconut_match_kwargs)  #758 (line in Coconut source)




if TYPE_CHECKING:  #770 (line in Coconut source)
    _Rendering = _coconut.TypeAliasType("_Rendering", '(_coconut.typing.Tuple[_Layout, _Writing])')  # type: _coconut.typing.TypeAlias  #770 (line in Coconut source)
else:  #770 (line in Coconut source)
    _Rendering = _coconut_type_alias('_Rendering', '(_coconut.typing.Tuple[_Layout, _Writing])', _coconut.globals())  #770 (line in Coconut source)



_no_rendering: _Rendering = (_no_layout, _no_writing)  #773 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #773 (line in Coconut source)


def _render(settings: RenderSettings, state: _Rendering, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Rendering, T.List[str]]):  #776 (line in Coconut source)
    """The text of an event, which can come later."""  #777 (line in Coconut source)
    layout, writing = state  #778 (line in Coconut source)
# (without a declaration, there's nothing at the beginning to put a newline after)
    pretty = settings.rsPretty and (settings.rsXMLDeclaration or not (isinstance)(event, EventBeginDocument))  #780 (line in Coconut source)
    new_layout, events = _prettify(layout, event) if pretty else (layout, [] if event is None else [event,])  #781 (line in Coconut source)
    pieces: T.List[_coconut.typing.Optional[Event]] = [*events, *([None,] if event is None else [])]  #782 (line in Coconut source)
    steps = list(scan(lambda at, piece: _render_event(settings, at[0], piece), pieces, (writing, [])))  #783 (line in Coconut source)
    return ((new_layout, steps[-1][0]), [text for _, texts in steps for text in texts])  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #776 (line in Coconut source)


def _render_events(settings: RenderSettings, events: _coconut.typing.Iterable[Event]) -> str:  #787 (line in Coconut source)
    """A whole document."""  #788 (line in Coconut source)
    return "".join(_transduce(_partial(_render, settings), _no_rendering, events))  #789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_events)  #787 (line in Coconut source)


__all__ = ["ParseSettings", "RenderSettings", "DecodeEntities", "DecodeIllegalCharacters"]  #792 (line in Coconut source)
