#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd3578726

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import re as _re  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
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
    return flatten(map(_coconut.operator.itemgetter((1)), scan(lambda at, x: step(at[0], x), _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: xs), lambda: [None, None]))), (state, ()))))  #45 (line in Coconut source)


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



class ParseSettings(_coconut.NamedTuple("ParseSettings", [("psDecodeEntities", 'DecodeEntities'), ("psRetainNamespaces", 'bool'), ("psDecodeIllegalCharacters", 'DecodeIllegalCharacters'), ("psEntityExpansionSizeLimit", 'int'), ("psIgnoreInternalEntityDeclarations", 'bool')])):  #57 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_Token = _coconut.class_named(_coconut_py_str('Token'))(_coconut_union_Token)  #81 (line in Coconut source)
class TokenXMLDeclaration(_coconut_union_Token, _coconut.NamedTuple("TokenXMLDeclaration", [("attributes", 'T.List[_TAttribute]')]), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('attributes',)  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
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
class TokenInstruction(_coconut_union_Token, _coconut.NamedTuple("TokenInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('instruction',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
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

class TokenBeginElement(_coconut_union_Token, _coconut.NamedTuple("TokenBeginElement", [("name", '_TName'), ("attributes", 'T.List[_TAttribute]'), ("closed", 'bool'), ("indent", 'int')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('name', 'attributes', 'closed', 'indent')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        name: _TName  #86 (line in Coconut source)
        attributes: T.List[_TAttribute]  #86 (line in Coconut source)
        closed: bool  #86 (line in Coconut source)
        indent: int  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes, closed, indent,) = _coconut.data_field_getters(4)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes', 'closed', 'indent'))  #86 (line in Coconut source)

class TokenEndElement(_coconut_union_Token, _coconut.NamedTuple("TokenEndElement", [("name", '_TName')]), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('name',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        name: _TName  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #93 (line in Coconut source)
class TokenContent(_coconut_union_Token, _coconut.NamedTuple("TokenContent", [("content", 'Content')]), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('content',)  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        content: Content  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #94 (line in Coconut source)
class TokenComment(_coconut_union_Token, _coconut.NamedTuple("TokenComment", [("text", 'str')]), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('text',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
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

class TokenDoctype(_coconut_union_Token, _coconut.NamedTuple("TokenDoctype", [("name", 'str'), ("external", 'Maybe[ExternalID]'), ("entities", 'T.List[(_coconut.typing.Tuple[str, str])]')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('name', 'external', 'entities')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        name: str  #97 (line in Coconut source)
        external: Maybe[ExternalID]  #97 (line in Coconut source)
        entities: T.List[(_coconut.typing.Tuple[str, str])]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, external, entities,) = _coconut.data_field_getters(3)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'external', 'entities'))  #97 (line in Coconut source)

class TokenCDATA(_coconut_union_Token, _coconut.NamedTuple("TokenCDATA", [("text", 'str')]), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('text',)  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        text: str  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #103 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    Token: _coconut.typing.TypeAlias = TokenXMLDeclaration | TokenInstruction | TokenBeginElement | TokenEndElement | TokenContent | TokenComment | TokenDoctype | TokenCDATA  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _coconut_union_Token.__union_variants__ = (TokenXMLDeclaration, TokenInstruction, TokenBeginElement, TokenEndElement, TokenContent, TokenComment, TokenDoctype, TokenCDATA)  #81 (line in Coconut source)
    _coconut_union_Token.__union__ = _coconut_union_Token  #81 (line in Coconut source)
    Token = _coconut_union_Token  #81 (line in Coconut source)

class _Malformed(Exception):  #106 (line in Coconut source)
    """What was expected at an index (this exception's arguments)."""  #107 (line in Coconut source)


_S = r"[ \t\r\n]*"  #110 (line in Coconut source)
_IDENT = r"[^&<>:?=\"'/;#\[\] \t\r\n]+"  #111 (line in Coconut source)
_NAME = f"{_IDENT}(?::{_IDENT})?"  #112 (line in Coconut source)
_QUOTED = r"""(?:"[^"]*"|'[^']*')"""  #113 (line in Coconut source)
_ATTRIBUTE = fr"""{_S}({_NAME}){_S}={_S}(?:"([^"<]*)"|'([^'<]*)')"""  #114 (line in Coconut source)
_ATTRIBUTES = fr"""((?:{_S}{_NAME}{_S}={_S}(?:"[^"<]*"|'[^'<]*'))*){_S}"""  #115 (line in Coconut source)
_DECLARATION = r"""<!--(?s:.*?)-->|<(?!!--)(?:[^\]<>"']|"[^"]*"|'[^']*')*>|[^\]<>]"""  #116 (line in Coconut source)
_ENTITY = fr"<!ENTITY{_S}(%{_S})?({_IDENT}){_S}({_QUOTED}){_S}>"  #117 (line in Coconut source)

_find_attributes = _re.compile(_ATTRIBUTE).findall  #119 (line in Coconut source)
_find_declared = _re.compile(f"{_ENTITY}|{_DECLARATION}").findall  #120 (line in Coconut source)
_begin = _re.compile(fr"<{_S}({_NAME}){_ATTRIBUTES}(/{_S})?>")  #121 (line in Coconut source)
_end = _re.compile(fr"</{_S}({_NAME}){_S}>")  #122 (line in Coconut source)
_xml_declaration = _re.compile(fr"<\?xml(?={_S}\?|[ \t\r\n]){_ATTRIBUTES}\?>(?:\r?\n)?")  #123 (line in Coconut source)
_instruction = _re.compile(fr"<\?({_IDENT}){_S}((?s:.*?))\?>")  #124 (line in Coconut source)
_comment = _re.compile(r"<!--((?s:.*?))-->")  #125 (line in Coconut source)
_cdata = _re.compile(r"<!\[CDATA\[((?s:.*?))\]\]>")  #126 (line in Coconut source)
_doctype = _re.compile(  #127 (line in Coconut source)
    fr"<!DOCTYPE{_S}({_NAME}){_S}(?:(PUBLIC){_S}({_QUOTED}){_S}({_QUOTED})|(SYSTEM){_S}({_QUOTED}))?{_S}"  #128 (line in Coconut source)
    + fr"(?:\[((?:{_DECLARATION})*)\]{_S})?>(?:\r?\n)?")  #129 (line in Coconut source)
_text = _re.compile(r"[^<&]+")  #131 (line in Coconut source)
_reference = _re.compile(fr"&(?:#x([0-9a-fA-F]+)|#([0-9]+)|({_NAME}));")  #132 (line in Coconut source)
_attribute_content = _re.compile(r"[^&]+|&[^;]*;?")  #133 (line in Coconut source)
# (a tag that hasn't ended yet, as opposed to one that never can)
_unfinished_tag = _re.compile(  #135 (line in Coconut source)
    r"""<(?:[^<>"']|"[^"<]*"|'[^'<]*')*(?:"[^"<]*|'[^'<]*)?\Z""")  #136 (line in Coconut source)
_unfinished_reference = _re.compile(r"&[^; \t\r\n<&]*\Z")  #138 (line in Coconut source)


def _split_name(name: str) -> _TName:  #141 (line in Coconut source)
    prefix, colon, local = name.partition(":")  #142 (line in Coconut source)
    return (prefix, local) if colon else ("", name)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_name)  #141 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _normal(text: str) -> str:  #146 (line in Coconut source)
    """Every end of a line as a newline."""  #147 (line in Coconut source)
    if "\r" in text:  #148 (line in Coconut source)
        return _coconut_tail_call_of(text.replace("\r\n", "\n").replace)("\r", "\n")  #148 (line in Coconut source)
    return text  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal)  #146 (line in Coconut source)


_own_entities = {"lt": "<", "gt": ">", "amp": "&", "quot": '"', "apos": "'"}  #151 (line in Coconut source)


def _is_valid(n: int) -> bool:  #154 (line in Coconut source)
    """Whether XML allows a character."""  #155 (line in Coconut source)
    return (  #156 (line in Coconut source)
        n in (0x9, 0xa, 0xd)  #157 (line in Coconut source)
        or 0x20 <= n <= 0xd7ff  #158 (line in Coconut source)
        or 0xe000 <= n <= 0xfffd  #159 (line in Coconut source)
        or 0x10000 <= n <= 0x10ffff)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_valid)  #154 (line in Coconut source)


def _reference_at(settings: ParseSettings, text: str, i: int) -> (_coconut.typing.Tuple[Content, int]):  #164 (line in Coconut source)
    """What a reference that starts at i stands for, and where it ends."""  #165 (line in Coconut source)
    found = _reference.match(text, i)  #166 (line in Coconut source)
    if not found:  #167 (line in Coconut source)
        raise _Malformed("reference", i)  #168 (line in Coconut source)
    hexadecimal, decimal, entity = found.groups()  #169 (line in Coconut source)
    if entity:  #170 (line in Coconut source)
        content = (  #171 (line in Coconut source)
            ContentText(_own_entities[entity])  #172 (line in Coconut source)
            if entity in _own_entities  #173 (line in Coconut source)
            else settings.psDecodeEntities(entity))  #174 (line in Coconut source)
        return (content, found.end())  #176 (line in Coconut source)
    # (a number that's longer than any character's isn't worth reading)
    digits = (hexadecimal or decimal).lstrip("0")  #178 (line in Coconut source)
    n = int(digits or "0", 16 if hexadecimal else 10) if len(digits) < 9 else -1  #179 (line in Coconut source)
    _coconut_case_match_to_0 = Just(chr(n)) if _is_valid(n) else settings.psDecodeIllegalCharacters(n)  #180 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #181 (line in Coconut source)
    if TYPE_CHECKING:  #181 (line in Coconut source)
        _coconut_match_set_name_char = _coconut.unmatched  #181 (line in Coconut source)
        char = _coconut.unmatched  #181 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #181 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #181 (line in Coconut source)
            _coconut_match_set_name_char = _coconut_match_temp_0[0]  #181 (line in Coconut source)
            _coconut_case_match_check_0 = True  #181 (line in Coconut source)
    if _coconut_case_match_check_0:  #181 (line in Coconut source)
        char = _coconut_match_set_name_char  #181 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #181 (line in Coconut source)
        return (ContentText(char), found.end())  #182 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #183 (line in Coconut source)
        raise _Malformed(  #184 (line in Coconut source)
            f"Invalid character from {'hexadecimal' if hexadecimal else 'decimal'} character reference.",  #185 (line in Coconut source)
            i)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference_at)  #164 (line in Coconut source)


def _contents(settings: ParseSettings, value: str, i: int) -> T.List[Content]:  #190 (line in Coconut source)
    """An attribute's value, which starts at i."""  #191 (line in Coconut source)
    return [ContentText(_normal(value)),] if value and "&" not in value else [  #192 (line in Coconut source)
        ContentText(_normal(piece.group())) if piece.group()[0] != "&"  #193 (line in Coconut source)
        else _whole_reference(settings, piece.group(), i)  #194 (line in Coconut source)
        for piece in _attribute_content.finditer(value)]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #190 (line in Coconut source)


def _whole_reference(settings: ParseSettings, piece: str, i: int) -> Content:  #199 (line in Coconut source)
    try:  #200 (line in Coconut source)
        return _reference_at(settings, piece, 0)[0]  #201 (line in Coconut source)
    except _Malformed as err:  #202 (line in Coconut source)
        raise _Malformed(err.args[0], i) from None  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_reference)  #199 (line in Coconut source)


def _attributes(settings: ParseSettings, text: str, i: int) -> T.List[_TAttribute]:  #206 (line in Coconut source)
    return [  #207 (line in Coconut source)
        (_split_name(name), _contents(settings, double or single, i))  #208 (line in Coconut source)
        for name, double, single in _find_attributes(text)  #209 (line in Coconut source)
        ] if text else []  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes)  #206 (line in Coconut source)


def _declared_entities(subset: _coconut.typing.Optional[str]) -> T.List[(_coconut.typing.Tuple[str, str])]:  #213 (line in Coconut source)
    return [(name, quoted[1:-1])  #214 (line in Coconut source)
        for parameter, name, quoted in _find_declared(subset or "")  #215 (line in Coconut source)
        if name and not parameter]  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declared_entities)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _tag_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #220 (line in Coconut source)
    """The token that starts with a < at i, and where it ends, unless it isn't one."""  #221 (line in Coconut source)
    _coconut_case_match_to_1 = text[i + 1:i + 2]  #222 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #223 (line in Coconut source)
    if TYPE_CHECKING:  #223 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #223 (line in Coconut source)
    if _coconut_case_match_to_1 == "/":  #223 (line in Coconut source)
        _coconut_case_match_check_1 = True  #223 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #223 (line in Coconut source)
        return _coconut_tail_call_of(_found)(  #224 (line in Coconut source)
            _end.match(text, i), lambda found: TokenEndElement(_split_name(found[1])))  #225 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #227 (line in Coconut source)
        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #227 (line in Coconut source)
        if _coconut_case_match_to_1 == "?":  #227 (line in Coconut source)
            _coconut_case_match_check_1 = True  #227 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #227 (line in Coconut source)
            return _coconut_tail_call_of(_instruction_at)(settings, text, i)  #228 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #229 (line in Coconut source)
        if TYPE_CHECKING:  #229 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #229 (line in Coconut source)
        if _coconut_case_match_to_1 == "!":  #229 (line in Coconut source)
            _coconut_case_match_check_1 = True  #229 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #229 (line in Coconut source)
            return _coconut_tail_call_of(_marked_at)(settings, text, i)  #230 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #231 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_begin.match(text, i), lambda found: (  #232 (line in Coconut source)
            TokenBeginElement(  #233 (line in Coconut source)
                _split_name(found[1]),  #234 (line in Coconut source)
                _attributes(settings, found[2], i),  #235 (line in Coconut source)
                bool(found[3]),  #236 (line in Coconut source)
                0)))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_at)  #220 (line in Coconut source)


def _found(found: _coconut.typing.Optional[_re.Match[str]], make: _coconut.typing.Callable[[_re.Match[str]], Token]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #242 (line in Coconut source)
    return None if found is None else (make(found), found.end())  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #242 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _instruction_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #246 (line in Coconut source)
    declaration = _xml_declaration.match(text, i)  #247 (line in Coconut source)
    if declaration:  #248 (line in Coconut source)
        return (  #249 (line in Coconut source)
            TokenXMLDeclaration(_attributes(settings, declaration[1], i)),  #250 (line in Coconut source)
            declaration.end())  #251 (line in Coconut source)
    found = _instruction.match(text, i)  #253 (line in Coconut source)
    # (<?xml ...?> with something else in it isn't an instruction either)
    return _coconut_tail_call_of(_found)(  #255 (line in Coconut source)
        found if found and found[1] != "xml" else None,  #256 (line in Coconut source)
        lambda found: TokenInstruction(Instruction(found[1], found[2])))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_instruction_at)  #246 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _marked_at(settings: ParseSettings, text: str, i: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #261 (line in Coconut source)
    """The same, for one that starts with <!."""  #262 (line in Coconut source)
    if text.startswith("<!--", i):  #263 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_comment.match(text, i), lambda found: TokenComment(found[1]))  #264 (line in Coconut source)
    if text.startswith("<![CDATA[", i):  #265 (line in Coconut source)
        return _coconut_tail_call_of(_found)(_cdata.match(text, i), lambda found: TokenCDATA(found[1]))  #266 (line in Coconut source)
    return _coconut_tail_call_of(_found)(_doctype.match(text, i), _coconut_partial(_doctype_token, settings))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marked_at)  #261 (line in Coconut source)


def _doctype_token(settings: ParseSettings, found: _re.Match[str]) -> Token:  #270 (line in Coconut source)
    name, public, public_id, public_uri, system, system_uri, subset = found.groups()  #271 (line in Coconut source)
    external: Maybe[ExternalID] = (  #272 (line in Coconut source)
        Just(PublicID(public_id[1:-1], public_uri[1:-1])) if public  #273 (line in Coconut source)
        else Just(SystemID(system_uri[1:-1])) if system  #274 (line in Coconut source)
        else nothing)  #275 (line in Coconut source)
    entities = (  #277 (line in Coconut source)
        [] if settings.psIgnoreInternalEntityDeclarations else _declared_entities(subset))  #278 (line in Coconut source)
    return TokenDoctype(name, external, entities)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doctype_token)  #270 (line in Coconut source)


def _token_at(settings: ParseSettings, text: str, i: int, at_end: bool) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Token, int])]:  #283 (line in Coconut source)
    """
    The token at i, and where it ends, or None if that depends on what comes
    next. Raises a _Malformed if there can't be one.
    """  #287 (line in Coconut source)
    if text[i] == "&":  #288 (line in Coconut source)
        if not at_end and _unfinished_reference.match(text, i):  #289 (line in Coconut source)
            return None  #290 (line in Coconut source)
        content, end = _reference_at(settings, text, i)  #291 (line in Coconut source)
        return (TokenContent(content), end)  #292 (line in Coconut source)
    if text[i] != "<":  #293 (line in Coconut source)
        found = _text.match(text, i)  #294 (line in Coconut source)
        if found is None or (found.end() == len(text) and not at_end):  #295 (line in Coconut source)
            return None  #296 (line in Coconut source)
        return (TokenContent(ContentText(_normal(found[0]))), found.end())  #297 (line in Coconut source)
    token = _tag_at(settings, text, i)  #298 (line in Coconut source)
    # (the newline after some of them belongs to them)
    if token is None or (  #300 (line in Coconut source)
        token[1] == len(text)  #301 (line in Coconut source)
        and not at_end  #302 (line in Coconut source)
        and (_coconut.isinstance)(token[0], (TokenXMLDeclaration, TokenDoctype))):  #303 (line in Coconut source)
        if at_end or (token is None and _cannot_end(text, i)):  #305 (line in Coconut source)
            raise _Malformed(_expected(text, i), i)  #306 (line in Coconut source)
        return None  #307 (line in Coconut source)
    return token  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token_at)  #283 (line in Coconut source)


def _cannot_end(text: str, i: int) -> bool:  #311 (line in Coconut source)
    """Whether a tag isn't one, whatever comes next."""  #312 (line in Coconut source)
    return text[i + 1:i + 2] not in ("", "!", "?") and not _unfinished_tag.match(text, i)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cannot_end)  #311 (line in Coconut source)


def _expected(text: str, i: int) -> str:  #316 (line in Coconut source)
    return ("close tag" if text.startswith("</", i)  #317 (line in Coconut source)
        else "instruction" if text.startswith("<?", i)  #318 (line in Coconut source)
        else "comment" if text.startswith("<!--", i)  #319 (line in Coconut source)
        else "CDATA" if text.startswith("<![", i)  #320 (line in Coconut source)
        else "DOCTYPE" if text.startswith("<!", i)  #321 (line in Coconut source)
        else "open tag")  #322 (line in Coconut source)


# Tokens from text. The state is the text that's left, and where it starts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #316 (line in Coconut source)


class _Unread(_coconut.NamedTuple("_Unread", [("text", 'str'), ("position", 'Position')])):  #329 (line in Coconut source)
    __slots__ = ()  #329 (line in Coconut source)
    _coconut_is_data = True  #329 (line in Coconut source)
    __match_args__ = ('text', 'position')  #329 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #329 (line in Coconut source)
    def __eq__(self, other):  #329 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #329 (line in Coconut source)
    def __hash__(self):  #329 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #329 (line in Coconut source)
    if not TYPE_CHECKING:  #329 (line in Coconut source)
        text: str  #329 (line in Coconut source)
        position: Position  #329 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #329 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #329 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #329 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #329 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #329 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, position,) = _coconut.data_field_getters(2)  #329 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #329 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'position'))  #329 (line in Coconut source)
class _Failed(_coconut.NamedTuple("_Failed", [("error", 'Exception')])):  #330 (line in Coconut source)
    __slots__ = ()  #330 (line in Coconut source)
    _coconut_is_data = True  #330 (line in Coconut source)
    __match_args__ = ('error',)  #330 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #330 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #330 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #330 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #330 (line in Coconut source)
    def __eq__(self, other):  #330 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #330 (line in Coconut source)
    def __hash__(self):  #330 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #330 (line in Coconut source)
    if not TYPE_CHECKING:  #330 (line in Coconut source)
        error: Exception  #330 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #330 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #330 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #330 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #330 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #330 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #330 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #330 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #330 (line in Coconut source)


_unread = _Unread("", Position(1, 1, 0))  #333 (line in Coconut source)


if TYPE_CHECKING:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def _tokenize(settings: ParseSettings, state: T.Any, chunk: _coconut.typing.Optional[str]) -> _Step:  #336 (line in Coconut source)
        """
    Reads tokens, each with where it is. When one's malformed, the ones before
    it still come out first, and then the next step raises.
    """  #336 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #336 (line in Coconut source)
            if _coconut.isinstance(state, _Failed) or _coconut.isinstance(state, _Unread):  #336 (line in Coconut source)
                pass  #336 (line in Coconut source)
            else:  #336 (line in Coconut source)
                _coconut.match_must_be_total(state)  #336 (line in Coconut source)
        if _coconut.isinstance(state, _Failed):  #342 (line in Coconut source)
            err = state.error  #342 (line in Coconut source)
            raise err  #343 (line in Coconut source)
        if _coconut.isinstance(state, _Unread):  #344 (line in Coconut source)
            text = state.text  #344 (line in Coconut source)
            position = state.position  #344 (line in Coconut source)
            return _tokens_from(settings, text + (chunk or ""), 0, position, chunk is None, ())  #345 (line in Coconut source)


        raise _coconut.NotImplementedError  #336 (line in Coconut source)
else:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    @_coconut_match_params('2 settings, state, chunk', {"settings": 'ParseSettings', "state": 'T.Any', "chunk": '_coconut.typing.Optional[str]', "return": '_Step'})  #336 (line in Coconut source)
    def _tokenize(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)
        """
    Reads tokens, each with where it is. When one's malformed, the ones before
    it still come out first, and then the next step raises.
    """  #336 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #336 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
        if not _coconut_match_check_0:  #342 (line in Coconut source)
            if _coconut_match_args_len == 3:  #342 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _Failed):  #342 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _Failed and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, _Failed, '_Failed', 1)  #342 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #342 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_2[0]  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_0 = True  #342 (line in Coconut source)
            if _coconut_match_check_0:  #342 (line in Coconut source)
                err = _coconut_match_set_name_err  #342 (line in Coconut source)

                raise err  #343 (line in Coconut source)

        if not _coconut_match_check_0:  #344 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("settings" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("chunk" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #344 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #344 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("chunk")  #344 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, _Unread):  #344 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Unread and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, _Unread, '_Unread', 2)  #344 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_4  #344 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #344 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[0]  #344 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_5[1]  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_0 = True  #344 (line in Coconut source)
            if _coconut_match_check_0:  #344 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #344 (line in Coconut source)
                text = _coconut_match_set_name_text  #344 (line in Coconut source)
                position = _coconut_match_set_name_position  #344 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #344 (line in Coconut source)

                return _coconut_tail_call_of(_tokens_from)(settings, text + (chunk or ""), 0, position, chunk is None, ())  #345 (line in Coconut source)



        if _coconut_match_check_0 is False:  #336 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tokenize', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)




@_coconut_tco  #348 (line in Coconut source)
def _tokens_from(  #348 (line in Coconut source)
    settings: ParseSettings,  #349 (line in Coconut source)
    text: str,  #350 (line in Coconut source)
    i: int,  #351 (line in Coconut source)
    position: Position,  #352 (line in Coconut source)
    at_end: bool,  #353 (line in Coconut source)
    found: T.Any  #354 (line in Coconut source)
    ) -> _Step:  #355 (line in Coconut source)
    while True:  #348 (line in Coconut source)
        if i == len(text):  #356 (line in Coconut source)
            return (_Unread("", position), _in_order(found))  #357 (line in Coconut source)
        try:  #358 (line in Coconut source)
            token = _token_at(settings, text, i, at_end)  #359 (line in Coconut source)
        except _Malformed as err:  #360 (line in Coconut source)
            failure = ParseError([err.args[0],], "Failed reading", position)  #361 (line in Coconut source)
            return (_Failed(failure), _in_order(found))  #362 (line in Coconut source)
        if token is None:  #363 (line in Coconut source)
            return (_Unread(text[i:], position), _in_order(found))  #364 (line in Coconut source)
        end = position.after(text[i:token[1]])  #365 (line in Coconut source)
        try:  #366 (line in Coconut source)
            _coconut_tre_check_0 = _tokens_from is _coconut_recursive_func_0  #366 (line in Coconut source)
        except _coconut.NameError:  #366 (line in Coconut source)
            _coconut_tre_check_0 = False  #366 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #366 (line in Coconut source)
            (settings, text, i, position, at_end, found,) = (  #366 (line in Coconut source)
                settings,  #367 (line in Coconut source)
                text,  #368 (line in Coconut source)
                token[1],  #369 (line in Coconut source)
                end,  #370 (line in Coconut source)
                at_end,  #371 (line in Coconut source)
                ((PositionRange(position, end), token[0]), found),)  #372 (line in Coconut source)
            continue  #366 (line in Coconut source)
        else:  #366 (line in Coconut source)
            return _coconut_tail_call_of(_tokens_from)(  #366 (line in Coconut source)
                settings,  #367 (line in Coconut source)
                text,  #368 (line in Coconut source)
                token[1],  #369 (line in Coconut source)
                end,  #370 (line in Coconut source)
                at_end,  #371 (line in Coconut source)
                ((PositionRange(position, end), token[0]), found))  #372 (line in Coconut source)
        return None  #348 (line in Coconut source)


_coconut_recursive_func_0 = _tokens_from  #348 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens_from)  #348 (line in Coconut source)


def _in_order(linked: T.Any) -> T.List[T.Any]:  #376 (line in Coconut source)
    return list(  #376 (line in Coconut source)
        unfold(lambda cell: cell or None, linked)  #377 (line in Coconut source)
        )[::-1]  #378 (line in Coconut source)


# Events from tokens. The state is the entities that have been declared, and the namespaces of
# each element that's open, innermost first:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #376 (line in Coconut source)


class _Level(_coconut.NamedTuple("_Level", [("default", 'Maybe[str]'), ("prefixes", 'T.Mapping[str, str]')])):  #385 (line in Coconut source)
    __slots__ = ()  #385 (line in Coconut source)
    _coconut_is_data = True  #385 (line in Coconut source)
    __match_args__ = ('default', 'prefixes')  #385 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #385 (line in Coconut source)
    def __eq__(self, other):  #385 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #385 (line in Coconut source)
    def __hash__(self):  #385 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #385 (line in Coconut source)
    if not TYPE_CHECKING:  #385 (line in Coconut source)
        default: Maybe[str]  #385 (line in Coconut source)
        prefixes: T.Mapping[str, str]  #385 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #385 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #385 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #385 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #385 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #385 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default, prefixes,) = _coconut.data_field_getters(2)  #385 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #385 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('default', 'prefixes'))  #385 (line in Coconut source)


_top = _Level(nothing, {})  #388 (line in Coconut source)
_XML_NAMESPACE = "http://www.w3.org/XML/1998/namespace"  #389 (line in Coconut source)


def _is_xmlns(name: _TName) -> bool:  #392 (line in Coconut source)
    return name[0] == "xmlns" or name == ("", "xmlns")  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_xmlns)  #392 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def _declare(level: _Level, attribute: _TAttribute) -> _Level:  #395 (line in Coconut source)
    (prefix, local), value = attribute  #396 (line in Coconut source)
    namespace = _flat(value)  #397 (line in Coconut source)
    if prefix:  #398 (line in Coconut source)
        return _coconut_tail_call_of(level._replace)(prefixes={**level.prefixes, local: namespace})  #399 (line in Coconut source)
    return _coconut_tail_call_of(level._replace)(default=Just(namespace) if namespace else nothing)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declare)  #395 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def _to_name(is_attribute: bool, level: _Level, name: _TName) -> Name:  #403 (line in Coconut source)
    prefix, local = name  #404 (line in Coconut source)
    if not prefix:  #405 (line in Coconut source)
        return _coconut_tail_call_of(_name)(  #406 (line in Coconut source)
            local,  #407 (line in Coconut source)
            None if is_attribute or not (isinstance)(level.default, Just) else level.default.x,  #408 (line in Coconut source)
            None)  #409 (line in Coconut source)
    return _coconut_tail_call_of(_name)(  #411 (line in Coconut source)
        local, _XML_NAMESPACE if prefix == "xml" else level.prefixes.get(prefix), prefix)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_name)  #403 (line in Coconut source)


@_lru_cache(1024)  #416 (line in Coconut source)
@_coconut_tco  #417 (line in Coconut source)
@_coconut_lazy_annotated  #417 (line in Coconut source)
def _name(local: str, namespace: _coconut.typing.Optional[str], prefix: _coconut.typing.Optional[str]) -> Name:  #417 (line in Coconut source)
    """A document's names are mostly the same ones, so this saves memory."""  #418 (line in Coconut source)
    return _coconut_tail_call_of(Name)(  #419 (line in Coconut source)
        local,  #420 (line in Coconut source)
        nothing if namespace is None else Just(namespace),  #421 (line in Coconut source)
        nothing if prefix is None else Just(prefix))  #422 (line in Coconut source)



if TYPE_CHECKING:  #426 (line in Coconut source)
    def _token_to_events(settings: ParseSettings, entities: T.Any, levels: T.Any, token: Token) -> (_coconut.typing.Tuple[T.Any, T.Any, T.List[Event]]):  #426 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #426 (line in Coconut source)
            if _coconut.isinstance(token, TokenBeginElement) or _coconut.isinstance(token, TokenEndElement) or _coconut.isinstance(token, TokenDoctype) or _coconut.isinstance(token, TokenComment) or _coconut.isinstance(token, TokenCDATA) or _coconut.isinstance(token, TokenInstruction) or _coconut.isinstance(token, TokenXMLDeclaration):  #426 (line in Coconut source)
                pass  #426 (line in Coconut source)
            elif _coconut.isinstance(token, TokenContent):  #426 (line in Coconut source)
                _coconut.match_unhandled(token)  #426 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = token[0]  #426 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ContentText, 1)[0] or ContentText) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ContentEntity, 1)[0] or ContentEntity):  #426 (line in Coconut source)
                    pass  #426 (line in Coconut source)
                else:  #426 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #426 (line in Coconut source)
            else:  #426 (line in Coconut source)
                _coconut.match_must_be_total(token)  #426 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #433 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #461 (line in Coconut source)
        if _coconut.isinstance(token, TokenContent) and _coconut.isinstance(token.content, ContentText) and _coconut.bool():  #437 (line in Coconut source)
            _coconut_case_token_0 = token  #438 (line in Coconut source)
            return (entities, levels, [EventContent(_coconut_case_token_0.content),])  #438 (line in Coconut source)
        if _coconut.isinstance(token, TokenBeginElement):  #439 (line in Coconut source)
            _coconut_case_name_0 = token.name  #439 (line in Coconut source)
            attributes = token.attributes  #439 (line in Coconut source)
            closed = token.closed  #439 (line in Coconut source)
            _coconut_case_declared_0 = [attribute for attribute in attributes if _is_xmlns(attribute[0])]  #440 (line in Coconut source)
            _coconut_case_level_0 = reduce(_declare, _coconut_case_declared_0, levels[0] if levels else _top)  #441 (line in Coconut source)
            event_name = _to_name(False, _coconut_case_level_0, _coconut_case_name_0)  #442 (line in Coconut source)
            kept = attributes if settings.psRetainNamespaces or not _coconut_case_declared_0 else [  #443 (line in Coconut source)
                attribute for attribute in attributes if not _is_xmlns(attribute[0])]  #444 (line in Coconut source)
            begin = EventBeginElement(event_name, [(  #446 (line in Coconut source)
                    Name(f"xmlns:{key[1]}") if key[0] == "xmlns" else _to_name(  #448 (line in Coconut source)
                        True, _coconut_case_level_0, key),  #449 (line in Coconut source)
                    _resolved(settings, entities, value) if entities else value)  #451 (line in Coconut source)
                for key, value in kept])  #453 (line in Coconut source)
            if closed:  #455 (line in Coconut source)
                return (entities, levels, [begin, EventEndElement(event_name)])  #456 (line in Coconut source)
            return (entities, (_coconut_case_level_0, levels), [begin,])  #457 (line in Coconut source)
        if _coconut.isinstance(token, TokenEndElement):  #458 (line in Coconut source)
            _coconut_case_name_1 = token.name  #458 (line in Coconut source)
            _coconut_case_level_1, outer = levels or (_top, ())  #459 (line in Coconut source)
            return (entities, outer, [EventEndElement(_to_name(False, _coconut_case_level_1, _coconut_case_name_1)),])  #460 (line in Coconut source)
        if _coconut.isinstance(token, TokenContent) and _coconut.isinstance(token.content, ContentEntity) and _coconut.bool():  #461 (line in Coconut source)
            _coconut_case_token_1 = _coconut_sentinel  #461 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(ContentEntity)(token.content))[0]  #461 (line in Coconut source)
            expanded = _expand(settings, entities, [_coconut_case_token_1,]) if _coconut_case_name_2 in entities else None  #462 (line in Coconut source)
            if expanded is None:  #463 (line in Coconut source)
                return (entities, levels, [EventContent(_coconut_case_token_1.content),])  #464 (line in Coconut source)
            inner_levels, events = _events_of(settings, levels, expanded)  #465 (line in Coconut source)
            return (entities, inner_levels, events)  #466 (line in Coconut source)
        if _coconut.isinstance(token, TokenDoctype):  #467 (line in Coconut source)
            _coconut_case_name_3 = token.name  #467 (line in Coconut source)
            external = token.external  #467 (line in Coconut source)
            _coconut_case_declared_1 = token.entities  #468 (line in Coconut source)
            return ({**dict(reversed(_coconut_case_declared_1)), **entities},  #468 (line in Coconut source)
                levels,  #469 (line in Coconut source)
                [EventBeginDoctype(_coconut_case_name_3, external), EventEndDoctype()])  #470 (line in Coconut source)
        if _coconut.isinstance(token, TokenComment):  #472 (line in Coconut source)
            _coconut_case_text_0 = token.text  #473 (line in Coconut source)
            return (entities, levels, [EventComment(_coconut_case_text_0),])  #473 (line in Coconut source)
        if _coconut.isinstance(token, TokenCDATA):  #475 (line in Coconut source)
            _coconut_case_text_1 = token.text  #475 (line in Coconut source)
            return (entities, levels, [EventCDATA(_coconut_case_text_1),])  #475 (line in Coconut source)
        if _coconut.isinstance(token, TokenInstruction):  #476 (line in Coconut source)
            instruction = token.instruction  #476 (line in Coconut source)
            return (entities, levels, [EventInstruction(instruction),])  #477 (line in Coconut source)
        if _coconut.isinstance(token, TokenXMLDeclaration):  #479 (line in Coconut source)
            return (entities, levels, [])  #479 (line in Coconut source)


        raise _coconut.NotImplementedError  #426 (line in Coconut source)
else:  #426 (line in Coconut source)
    @_coconut_match_params('0 settings, entities, levels, token', {"settings": 'ParseSettings', "entities": 'T.Any', "levels": 'T.Any', "token": 'Token', "return": '(_coconut.typing.Tuple[T.Any, T.Any, T.List[Event]])'})  #426 (line in Coconut source)
    def _token_to_events(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #426 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #426 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #426 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #426 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #426 (line in Coconut source)
        if not _coconut_match_check_1:  #433 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #433 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("entities" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("levels" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("token" in _coconut_match_kwargs)):  #433 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entities")  #433 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("levels")  #433 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("token")  #433 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TokenContent):  #433 (line in Coconut source)
                    _coconut_match_set_name_entities = _coconut_match_temp_6  #433 (line in Coconut source)
                    _coconut_match_set_name_levels = _coconut_match_temp_7  #433 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_8  #433 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TokenContent and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, TokenContent, 'TokenContent', 1)  #433 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #433 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #433 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, ContentText if TYPE_CHECKING or _coconut_type(ContentText) is _coconut_type else _coconut_checkable(ContentText)):  #433 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #433 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #433 (line in Coconut source)
                                if not _coconut_match_kwargs:  #433 (line in Coconut source)
                                    _coconut_match_check_1 = True  #433 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #433 (line in Coconut source)
                                _coconut_match_check_1 = None  #433 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_10, ContentText, 'ContentText', 1, ())  #433 (line in Coconut source)
            if _coconut_match_check_1:  #433 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #433 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #433 (line in Coconut source)
                token = _coconut_match_set_name_token  #433 (line in Coconut source)

                return (entities, levels, [EventContent(token.content),])  #438 (line in Coconut source)

        if not _coconut_match_check_1:  #439 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #439 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("settings" not in _coconut_match_kwargs) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #439 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #439 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #439 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #439 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3]  #439 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, TokenBeginElement):  #439 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is TokenBeginElement and _coconut.len(_coconut_match_temp_12) == 4 else _coconut_match_data_fields(_coconut_match_temp_12, TokenBeginElement, 'TokenBeginElement', 4)  #439 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #439 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #439 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_13[1]  #439 (line in Coconut source)
                        _coconut_match_set_name_closed = _coconut_match_temp_13[2]  #439 (line in Coconut source)
                        if not _coconut_match_kwargs:  #439 (line in Coconut source)
                            _coconut_match_check_1 = True  #439 (line in Coconut source)
            if _coconut_match_check_1:  #439 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #439 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #439 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #439 (line in Coconut source)
                name = _coconut_match_set_name_name  #439 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #439 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #439 (line in Coconut source)

                declared = [attribute for attribute in attributes if _is_xmlns(attribute[0])]  #440 (line in Coconut source)
                level = reduce(_declare, declared, levels[0] if levels else _top)  #441 (line in Coconut source)
                event_name = _to_name(False, level, name)  #442 (line in Coconut source)
                kept = attributes if settings.psRetainNamespaces or not declared else [  #443 (line in Coconut source)
                    attribute for attribute in attributes if not _is_xmlns(attribute[0])]  #444 (line in Coconut source)
                begin = EventBeginElement(event_name, [(  #446 (line in Coconut source)
                        Name(f"xmlns:{key[1]}") if key[0] == "xmlns" else _to_name(  #448 (line in Coconut source)
                            True, level, key),  #449 (line in Coconut source)
                        _resolved(settings, entities, value) if entities else value)  #451 (line in Coconut source)
                    for key, value in kept])  #453 (line in Coconut source)
                if closed:  #455 (line in Coconut source)
                    return (entities, levels, [begin, EventEndElement(event_name)])  #456 (line in Coconut source)
                return (entities, (level, levels), [begin,])  #457 (line in Coconut source)

        if not _coconut_match_check_1:  #458 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #458 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #458 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #458 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #458 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3]  #458 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, TokenEndElement):  #458 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is TokenEndElement and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, TokenEndElement, 'TokenEndElement', 1)  #458 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #458 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #458 (line in Coconut source)
                        if not _coconut_match_kwargs:  #458 (line in Coconut source)
                            _coconut_match_check_1 = True  #458 (line in Coconut source)
            if _coconut_match_check_1:  #458 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #458 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #458 (line in Coconut source)
                name = _coconut_match_set_name_name  #458 (line in Coconut source)

                level, outer = levels or (_top, ())  #459 (line in Coconut source)
                return (entities, outer, [EventEndElement(_to_name(False, level, name)),])  #460 (line in Coconut source)

        if not _coconut_match_check_1:  #461 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #461 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("settings" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("entities" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("levels" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("token" in _coconut_match_kwargs)):  #461 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("settings")  #461 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entities")  #461 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("levels")  #461 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("token")  #461 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, TokenContent):  #461 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_temp_16  #461 (line in Coconut source)
                    _coconut_match_set_name_entities = _coconut_match_temp_17  #461 (line in Coconut source)
                    _coconut_match_set_name_levels = _coconut_match_temp_18  #461 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_19  #461 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is TokenContent and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, TokenContent, 'TokenContent', 1)  #461 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #461 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20[0]  #461 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_21, ContentEntity if TYPE_CHECKING or _coconut_type(ContentEntity) is _coconut_type else _coconut_checkable(ContentEntity)):  #461 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #461 (line in Coconut source)
                            if _coconut_match_temp_22 is not None:  #461 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_22[0]  #461 (line in Coconut source)
                                if not _coconut_match_kwargs:  #461 (line in Coconut source)
                                    _coconut_match_check_1 = True  #461 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #461 (line in Coconut source)
                                _coconut_match_check_1 = None  #461 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_21, ContentEntity, 'ContentEntity', 1, ())  #461 (line in Coconut source)
            if _coconut_match_check_1:  #461 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #461 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #461 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #461 (line in Coconut source)
                token = _coconut_match_set_name_token  #461 (line in Coconut source)
                name = _coconut_match_set_name_name  #461 (line in Coconut source)

                expanded = _expand(settings, entities, [token,]) if name in entities else None  #462 (line in Coconut source)
                if expanded is None:  #463 (line in Coconut source)
                    return (entities, levels, [EventContent(token.content),])  #464 (line in Coconut source)
                inner_levels, events = _events_of(settings, levels, expanded)  #465 (line in Coconut source)
                return (entities, inner_levels, events)  #466 (line in Coconut source)

        if not _coconut_match_check_1:  #467 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #467 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #467 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #467 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #467 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3]  #467 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, TokenDoctype):  #467 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is TokenDoctype and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, TokenDoctype, 'TokenDoctype', 3)  #467 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #467 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_24[0]  #467 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_24[1]  #467 (line in Coconut source)
                        _coconut_match_set_name_declared = _coconut_match_temp_24[2]  #467 (line in Coconut source)
                        if not _coconut_match_kwargs:  #467 (line in Coconut source)
                            _coconut_match_check_1 = True  #467 (line in Coconut source)
            if _coconut_match_check_1:  #467 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #467 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #467 (line in Coconut source)
                name = _coconut_match_set_name_name  #467 (line in Coconut source)
                external = _coconut_match_set_name_external  #467 (line in Coconut source)
                declared = _coconut_match_set_name_declared  #467 (line in Coconut source)

                return ({**dict(reversed(declared)), **entities},  #468 (line in Coconut source)
                    levels,  #469 (line in Coconut source)
                    [EventBeginDoctype(name, external), EventEndDoctype()])  #470 (line in Coconut source)

        if not _coconut_match_check_1:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #472 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #472 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #472 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #472 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3]  #472 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, TokenComment):  #472 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is TokenComment and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, TokenComment, 'TokenComment', 1)  #472 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #472 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_26[0]  #472 (line in Coconut source)
                        if not _coconut_match_kwargs:  #472 (line in Coconut source)
                            _coconut_match_check_1 = True  #472 (line in Coconut source)
            if _coconut_match_check_1:  #472 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #472 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #472 (line in Coconut source)
                text = _coconut_match_set_name_text  #472 (line in Coconut source)

                return (entities, levels, [EventComment(text),])  #473 (line in Coconut source)

        if not _coconut_match_check_1:  #475 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #475 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #475 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #475 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #475 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3]  #475 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, TokenCDATA):  #475 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is TokenCDATA and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, TokenCDATA, 'TokenCDATA', 1)  #475 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #475 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_28[0]  #475 (line in Coconut source)
                        if not _coconut_match_kwargs:  #475 (line in Coconut source)
                            _coconut_match_check_1 = True  #475 (line in Coconut source)
            if _coconut_match_check_1:  #475 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #475 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #475 (line in Coconut source)
                text = _coconut_match_set_name_text  #475 (line in Coconut source)

                return (entities, levels, [EventCDATA(text),])  #475 (line in Coconut source)

        if not _coconut_match_check_1:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #476 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #476 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #476 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #476 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3]  #476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, TokenInstruction):  #476 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is TokenInstruction and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, TokenInstruction, 'TokenInstruction', 1)  #476 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #476 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_30[0]  #476 (line in Coconut source)
                        if not _coconut_match_kwargs:  #476 (line in Coconut source)
                            _coconut_match_check_1 = True  #476 (line in Coconut source)
            if _coconut_match_check_1:  #476 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #476 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #476 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #476 (line in Coconut source)

                return (entities, levels, [EventInstruction(instruction),])  #477 (line in Coconut source)

        if not _coconut_match_check_1:  #479 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #479 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("entities" not in _coconut_match_kwargs) and ("levels" not in _coconut_match_kwargs):  #479 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_args[1]  #479 (line in Coconut source)
                _coconut_match_set_name_levels = _coconut_match_args[2]  #479 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3]  #479 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, TokenXMLDeclaration):  #479 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is TokenXMLDeclaration and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, TokenXMLDeclaration, 'TokenXMLDeclaration', 1)  #479 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #479 (line in Coconut source)
                        if not _coconut_match_kwargs:  #479 (line in Coconut source)
                            _coconut_match_check_1 = True  #479 (line in Coconut source)
            if _coconut_match_check_1:  #479 (line in Coconut source)
                entities = _coconut_match_set_name_entities  #479 (line in Coconut source)
                levels = _coconut_match_set_name_levels  #479 (line in Coconut source)

                return (entities, levels, [])  #479 (line in Coconut source)



        if not _coconut_match_check_1:  #426 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token_to_events', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #426 (line in Coconut source)




def _events_of(  #482 (line in Coconut source)
    settings: ParseSettings,  #483 (line in Coconut source)
    levels: T.Any,  #484 (line in Coconut source)
    tokens: _coconut.typing.Iterable[Token]) -> (  #485 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.List[Event]]):  #486 (line in Coconut source)
    """The events of what an entity stands for."""  #487 (line in Coconut source)
    states = list(  #488 (line in Coconut source)
        scan(  #489 (line in Coconut source)
            lambda at, token: _token_to_events(settings, {}, at[1], token),  #490 (line in Coconut source)
            tokens,  #491 (line in Coconut source)
            ({}, levels, [])))  #492 (line in Coconut source)
    return (states[-1][1], [event for _, _, events in states for event in events])  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_events_of)  #482 (line in Coconut source)


def _resolved(  #498 (line in Coconut source)
    settings: ParseSettings,  #499 (line in Coconut source)
    entities: T.Any,  #500 (line in Coconut source)
    value: T.List[Content]  #501 (line in Coconut source)
    ) -> T.List[Content]:  #502 (line in Coconut source)
    """An attribute's value, with what its entities stand for."""  #503 (line in Coconut source)
    return [  #504 (line in Coconut source)
        token.content  #505 (line in Coconut source)
        for content in value  #506 (line in Coconut source)
        for token in (lambda _coconut_x: ([  #507 (line in Coconut source)
            TokenContent(content),] if _coconut_x is None else _coconut_x))(  #508 (line in Coconut source)
        _expand(settings, entities, [TokenContent(content),]))  #507 (line in Coconut source)
        if (_coconut.isinstance)(token, TokenContent)  #510 (line in Coconut source)
        ] if any(((isinstance)(content, ContentEntity) for content in value)) else value  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #498 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def _expand(  #514 (line in Coconut source)
    settings: ParseSettings,  #515 (line in Coconut source)
    entities: T.Any,  #516 (line in Coconut source)
    tokens: T.List[Token]) -> _coconut.typing.Optional[T.List[Token]]:  #517 (line in Coconut source)
    """
    What there is instead of the entities in some tokens, or None if one isn't
    known, isn't well formed, or comes to too much. Each entity that's
    replaced counts, so an entity that has itself in it does too.
    """  #523 (line in Coconut source)

    @_coconut_tco  #525 (line in Coconut source)
    def go(waiting: T.Any, size: int, found: T.Any) -> _coconut.typing.Optional[T.List[Token]]:  #525 (line in Coconut source)
        while True:  #525 (line in Coconut source)
            if size > settings.psEntityExpansionSizeLimit:  #526 (line in Coconut source)
                return None  #527 (line in Coconut source)
            if not waiting:  #528 (line in Coconut source)
                return _coconut_tail_call_of(_in_order)(found)  #529 (line in Coconut source)
            token, rest = waiting  #530 (line in Coconut source)
            if not ((_coconut.isinstance)(  #531 (line in Coconut source)
                token, TokenContent) and (isinstance)(token.content, ContentEntity)):  #532 (line in Coconut source)
                try:  #534 (line in Coconut source)
                    _coconut_tre_check_0 = go is _coconut_recursive_func_1  #534 (line in Coconut source)
                except _coconut.NameError:  #534 (line in Coconut source)
                    _coconut_tre_check_0 = False  #534 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #534 (line in Coconut source)
                    (waiting, size, found,) = (rest, size + len(_render_token(token).encode()), (token, found),)  #534 (line in Coconut source)
                    continue  #534 (line in Coconut source)
                else:  #534 (line in Coconut source)
                    return _coconut_tail_call_of(go)(rest, size + len(_render_token(token).encode()), (token, found))  #534 (line in Coconut source)

            inside = _inside(settings, entities, token.content.name)  #535 (line in Coconut source)
            if inside is None:  #538 (line in Coconut source)
                return None  #536 (line in Coconut source)
            return _coconut_tail_call_of(go)(  #539 (line in Coconut source)
                    reduce(lambda linked, inner: (inner, linked), reversed(inside), rest),  #540 (line in Coconut source)
                    size + 1,  #541 (line in Coconut source)
                    found)  #542 (line in Coconut source)
            return None  #525 (line in Coconut source)

    _coconut_recursive_func_1 = go  #525 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut, "Token": lambda: Token})  #525 (line in Coconut source)


    return _coconut_tail_call_of(go)(reduce(lambda linked, token: (token, linked), reversed(tokens), ()), 0, ())  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #514 (line in Coconut source)


def _inside(settings: ParseSettings, entities: T.Any, name: str) -> _coconut.typing.Optional[T.List[Token]]:  #549 (line in Coconut source)
    if name not in entities:  #550 (line in Coconut source)
        return None  #551 (line in Coconut source)
    try:  #552 (line in Coconut source)
        return [  #553 (line in Coconut source)
            token  #554 (line in Coconut source)
            for _,  #555 (line in Coconut source)
            token in _transduce(_partial(_tokenize, settings), _unread, [entities[name],])]  #556 (line in Coconut source)
    except ParseError:  #558 (line in Coconut source)
        return None  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #549 (line in Coconut source)


_no_events = ({}, ())  #562 (line in Coconut source)


def _eventize(settings: ParseSettings, at: _Step, positioned: T.Any) -> _Step:  #565 (line in Coconut source)
    """Events with where they are, from a token with where it is."""  #566 (line in Coconut source)
    position, token = positioned  #567 (line in Coconut source)
    (entities_before, levels_before), _ = at  #568 (line in Coconut source)
    entities, levels, events = _token_to_events(  #569 (line in Coconut source)
        settings, entities_before, levels_before, token)  #570 (line in Coconut source)
    return ((entities, levels), [(Just(position), event) for event in events])  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eventize)  #565 (line in Coconut source)


_no_text = (_unread, _no_events)  #575 (line in Coconut source)


def _parse_step(settings: ParseSettings, state: T.Any, chunk: _coconut.typing.Optional[str]) -> _Step:  #578 (line in Coconut source)
    """Events with where they are, from text, but without the beginning and the end of the document."""  #579 (line in Coconut source)
    unread, at = state  #580 (line in Coconut source)
    # (a byte order mark isn't part of the document)
    text = chunk.removeprefix("\ufeff") if chunk and unread == _unread else chunk  #582 (line in Coconut source)
    new_unread, tokens = _tokenize(settings, unread, text)  #583 (line in Coconut source)
    states = list(scan(_partial(_eventize, settings), tokens, (at, [])))  #584 (line in Coconut source)
    return ((new_unread, states[-1][0]), flatten(map(_coconut.operator.itemgetter((1)), states)))  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_step)  #578 (line in Coconut source)


def _parse_events(settings: ParseSettings, text: str) -> _coconut.typing.Iterable[T.Any]:  #588 (line in Coconut source)
    # (in pieces, since keeping the tokens of a large document around makes garbage collection slow)
    return (_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [(nothing, EventBeginDocument()),],  #590 (line in Coconut source)
        lambda: _transduce(  #591 (line in Coconut source)
            _partial(_parse_step, settings),  #592 (line in Coconut source)
            _no_text,  #593 (line in Coconut source)
            (text[i:i + 65536] for i in range(0, len(text), 65536))),  #594 (line in Coconut source)
        lambda: [(nothing, EventEndDocument()),]))))  #596 (line in Coconut source)


# The encoding of some bytes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_events)  #588 (line in Coconut source)


_marks = [  #603 (line in Coconut source)
    (b"\0\0\xfe\xff", "utf-32-be"),  #604 (line in Coconut source)
    (b"\xff\xfe\0\0", "utf-32-le"),  #605 (line in Coconut source)
    (b"\xfe\xff", "utf-16-be"),  #606 (line in Coconut source)
    (b"\xff\xfe", "utf-16-le"),  #607 (line in Coconut source)
    (b"\xef\xbb\xbf", "utf-8")]  #608 (line in Coconut source)
_unmarked = {  #610 (line in Coconut source)
    b"\0\0\0<": "utf-32-be",  #611 (line in Coconut source)
    b"<\0\0\0": "utf-32-le",  #612 (line in Coconut source)
    b"\0<\0?": "utf-16-be",  #613 (line in Coconut source)
    b"<\0?\0": "utf-16-le"}  #614 (line in Coconut source)
_declared_encoding = _re.compile(br"""<\?xml[^>]*?\sencoding\s*=\s*["']([\w.:-]+)["']""")  #616 (line in Coconut source)


def _encoding_of(start: bytes) -> (_coconut.typing.Tuple[str, int]):  #619 (line in Coconut source)
    """The name of an encoding, and how many bytes to skip, from how a document starts."""  #620 (line in Coconut source)
    marked = [(name, len(mark)) for mark, name in _marks if start.startswith(mark)]  #621 (line in Coconut source)
    declared = _declared_encoding.match(start)  #622 (line in Coconut source)
    return (  #623 (line in Coconut source)
        marked[0] if marked  #624 (line in Coconut source)
        else (_unmarked[start[:4]], 0) if start[:4] in _unmarked  #625 (line in Coconut source)
        else (_known_encoding(declared[1].decode("ascii", "replace")), 0) if declared  #626 (line in Coconut source)
        else ("utf-8", 0))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoding_of)  #619 (line in Coconut source)


def _known_encoding(name: str) -> str:  #631 (line in Coconut source)
    try:  #632 (line in Coconut source)
        # (bytes that say in ASCII that they're UTF-16 can't be)
        return name if "<".encode(name) == b"<" else "utf-8"  #634 (line in Coconut source)
    except (LookupError, UnicodeError):  #635 (line in Coconut source)
        return "utf-8"  #636 (line in Coconut source)


# Settings for writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known_encoding)  #631 (line in Coconut source)


if TYPE_CHECKING:  #642 (line in Coconut source)
    _AttrOrder = _coconut.TypeAliasType("_AttrOrder", '_coconut.typing.Callable[[Name, T.Mapping[Name, str]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Name, str])]]')  # type: _coconut.typing.TypeAlias  #642 (line in Coconut source)
else:  #642 (line in Coconut source)
    _AttrOrder = _coconut_type_alias('_AttrOrder', '_coconut.typing.Callable[[Name, T.Mapping[Name, str]], _coconut.typing.Iterable[(_coconut.typing.Tuple[Name, str])]]', _coconut.globals())  #642 (line in Coconut source)



def _in_name_order(  #645 (line in Coconut source)
    _: Name,  #646 (line in Coconut source)
    attributes: T.Mapping[Name, str]  #647 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[Name, str])]:  #648 (line in Coconut source)
    return sorted(attributes.items(), key=_coconut.operator.itemgetter((0)))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_name_order)  #645 (line in Coconut source)


class RenderSettings(_coconut.NamedTuple("RenderSettings", [("rsPretty", 'bool'), ("rsNamespaces", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("rsAttrOrder", '_AttrOrder'), ("rsUseCDATA", '_coconut.typing.Callable[[Content], bool]'), ("rsXMLDeclaration", 'bool')])):  #651 (line in Coconut source)
    """
    data RenderSettings = RenderSettings {rsPretty :: Bool, rsNamespaces :: [(Text, Text)], rsAttrOrder :: Name -> Map Name Text -> [(Name, Text)], rsUseCDATA :: Content -> Bool, rsXMLDeclaration :: Bool}
    -- whether to put elements on lines of their own; prefixes and what
    --  namespaces they're for, to declare at the start; what order the
    --  attributes of a Text.XML element go in; what text to write as CDATA;
    --  and whether to start with <?xml ...?>
    """  #664 (line in Coconut source)


    # Text from tokens:


    # (written as they are, a \r would be read as a newline, and in an attribute, all of these as spaces)
    __slots__ = ()  #651 (line in Coconut source)
    _coconut_is_data = True  #651 (line in Coconut source)
    __match_args__ = ('rsPretty', 'rsNamespaces', 'rsAttrOrder', 'rsUseCDATA', 'rsXMLDeclaration')  #651 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #651 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #651 (line in Coconut source)
    def __eq__(self, other):  #651 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #651 (line in Coconut source)
    def __hash__(self):  #651 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #651 (line in Coconut source)
    if not TYPE_CHECKING:  #651 (line in Coconut source)
        rsPretty: bool  #651 (line in Coconut source)
        rsNamespaces: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #651 (line in Coconut source)
        rsAttrOrder: _AttrOrder  #651 (line in Coconut source)
        rsUseCDATA: _coconut.typing.Callable[[Content], bool]  #651 (line in Coconut source)
        rsXMLDeclaration: bool  #651 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #651 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #651 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #651 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #651 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #651 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rsPretty, rsNamespaces, rsAttrOrder, rsUseCDATA, rsXMLDeclaration,) = _coconut.data_field_getters(5)  #651 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #651 (line in Coconut source)
    def __new__(cls,  #651 (line in Coconut source)
        rsPretty: bool=False,  #652 (line in Coconut source)
        rsNamespaces: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=(),  #653 (line in Coconut source)
        rsAttrOrder: _AttrOrder=_in_name_order,  #654 (line in Coconut source)
        rsUseCDATA: _coconut.typing.Callable[[Content], bool]=const(False),  #655 (line in Coconut source)
        rsXMLDeclaration: bool=True):  #656 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rsPretty, rsNamespaces, rsAttrOrder, rsUseCDATA, rsXMLDeclaration))  #651 (line in Coconut source)
    if not TYPE_CHECKING:  #651 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #651 (line in Coconut source)
        _field_defaults = {"rsPretty": __new__.__defaults__[0], "rsNamespaces": __new__.__defaults__[1], "rsAttrOrder": __new__.__defaults__[2], "rsUseCDATA": __new__.__defaults__[3], "rsXMLDeclaration": __new__.__defaults__[4]}  #651 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rsPretty', 'rsNamespaces', 'rsAttrOrder', 'rsUseCDATA', 'rsXMLDeclaration'))  #651 (line in Coconut source)

_text_escapes = str.maketrans({"<": "&lt;", ">": "&gt;", "&": "&amp;", "\r": "&#13;"})  #671 (line in Coconut source)
_attribute_escapes = str.maketrans({  #672 (line in Coconut source)
        "<": "&lt;",  #674 (line in Coconut source)
        "&": "&amp;",  #675 (line in Coconut source)
        '"': "&quot;",  #676 (line in Coconut source)
        "\t": "&#9;",  #677 (line in Coconut source)
        "\n": "&#10;",  #678 (line in Coconut source)
        "\r": "&#13;"})  #679 (line in Coconut source)


def _render_name(name: _TName) -> str:  #684 (line in Coconut source)
    return f"{name[0]}:{name[1]}" if name[0] else name[1]  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_name)  #684 (line in Coconut source)


def _render_attributes(before: str, attributes: _coconut.typing.Iterable[_TAttribute]) -> str:  #687 (line in Coconut source)
    return "".join(  #687 (line in Coconut source)
        [f'{before}{_render_name(name)}="{"".join([_render_content(_attribute_escapes, content) for content in value])}"'  #688 (line in Coconut source)
        for name, value in attributes])  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_attributes)  #687 (line in Coconut source)


if TYPE_CHECKING:  #693 (line in Coconut source)
    @_coconut_tco  #693 (line in Coconut source)
    def _render_content(escapes: T.Any, content: Content) -> str:  #693 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #693 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(ContentText, 1)[0] or ContentText) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentEntity, 1)[0] or ContentEntity):  #693 (line in Coconut source)
                pass  #693 (line in Coconut source)
            else:  #693 (line in Coconut source)
                _coconut.match_must_be_total(content)  #693 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #695 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #696 (line in Coconut source)
        if _coconut.isinstance(content, ContentText):  #695 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(ContentText)(content))[0]  #695 (line in Coconut source)
            return text.translate(escapes)  #695 (line in Coconut source)
        if _coconut.isinstance(content, ContentEntity):  #696 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(ContentEntity)(content))[0]  #696 (line in Coconut source)
            return f"&{name};"  #696 (line in Coconut source)


        raise _coconut.NotImplementedError  #693 (line in Coconut source)
else:  #693 (line in Coconut source)
    @_coconut_tco  #693 (line in Coconut source)
    @_coconut_match_params('2 escapes, content', {"escapes": 'T.Any', "content": 'Content', "return": 'str'})  #693 (line in Coconut source)
    def _render_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #693 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #693 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #693 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #693 (line in Coconut source)
        if not _coconut_match_check_2:  #695 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("escapes" not in _coconut_match_kwargs):  #695 (line in Coconut source)
                _coconut_match_set_name_escapes = _coconut_match_args[0]  #695 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #695 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, ContentText if TYPE_CHECKING or _coconut_type(ContentText) is _coconut_type else _coconut_checkable(ContentText)):  #695 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #695 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #695 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_34[0]  #695 (line in Coconut source)
                        if not _coconut_match_kwargs:  #695 (line in Coconut source)
                            _coconut_match_check_2 = True  #695 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #695 (line in Coconut source)
                        _coconut_match_check_2 = None  #695 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_33, ContentText, 'ContentText', 1, ())  #695 (line in Coconut source)
            if _coconut_match_check_2:  #695 (line in Coconut source)
                escapes = _coconut_match_set_name_escapes  #695 (line in Coconut source)
                text = _coconut_match_set_name_text  #695 (line in Coconut source)

                return _coconut_tail_call_of(text.translate)(escapes)  #695 (line in Coconut source)

        if not _coconut_match_check_2:  #696 (line in Coconut source)
            if _coconut_match_args_len == 2:  #696 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #696 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, ContentEntity if TYPE_CHECKING or _coconut_type(ContentEntity) is _coconut_type else _coconut_checkable(ContentEntity)):  #696 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, ContentEntity, 'ContentEntity', 1)  # type: _coconut_matched_fields  #696 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #696 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_36[0]  #696 (line in Coconut source)
                        if not _coconut_match_kwargs:  #696 (line in Coconut source)
                            _coconut_match_check_2 = True  #696 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #696 (line in Coconut source)
                        _coconut_match_check_2 = None  #696 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_35, ContentEntity, 'ContentEntity', 1, ())  #696 (line in Coconut source)
            if _coconut_match_check_2:  #696 (line in Coconut source)
                name = _coconut_match_set_name_name  #696 (line in Coconut source)

                return f"&{name};"  #696 (line in Coconut source)



        if not _coconut_match_check_2:  #693 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_content', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #693 (line in Coconut source)




if TYPE_CHECKING:  #699 (line in Coconut source)
    @_coconut_tco  #699 (line in Coconut source)
    def _render_token(token: Token) -> str:  #699 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #699 (line in Coconut source)
            if _coconut.isinstance(token, TokenContent) or _coconut.isinstance(token, TokenBeginElement) or _coconut.isinstance(token, TokenEndElement) or _coconut.isinstance(token, TokenCDATA) or _coconut.isinstance(token, TokenComment) or _coconut.isinstance(token, TokenDoctype) or _coconut.isinstance(token, TokenXMLDeclaration):  #699 (line in Coconut source)
                pass  #699 (line in Coconut source)
            elif _coconut.isinstance(token, TokenInstruction):  #699 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = token[0]  #699 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Instruction, 2)[0] or Instruction):  #699 (line in Coconut source)
                    pass  #699 (line in Coconut source)
                else:  #699 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #699 (line in Coconut source)
            else:  #699 (line in Coconut source)
                _coconut.match_must_be_total(token)  #699 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Instruction, 'Instruction', 2)  # type: _coconut_matched_fields  #712 (line in Coconut source)
        if _coconut.isinstance(token, TokenContent):  #701 (line in Coconut source)
            content = token.content  #701 (line in Coconut source)
            return _render_content(_text_escapes, content)  #701 (line in Coconut source)
        if _coconut.isinstance(token, TokenBeginElement):  #702 (line in Coconut source)
            _coconut_case_name_4 = token.name  #702 (line in Coconut source)
            _coconut_case_attributes_0 = token.attributes  #702 (line in Coconut source)
            closed = token.closed  #702 (line in Coconut source)
            indent = token.indent  #702 (line in Coconut source)
            # (the first of the attributes with the same name)
            _coconut_where_unique_0 = list({key: (key, value) for key, value in reversed(_coconut_case_attributes_0)}.values())[::-1] if len(  #705 (line in Coconut source)
                {key for key, _ in _coconut_case_attributes_0}  #706 (line in Coconut source)
                ) < len(_coconut_case_attributes_0) else _coconut_case_attributes_0  #707 (line in Coconut source)
            _coconut_where_before_0 = " " if indent == 0 or len(_coconut_where_unique_0) < 3 else "\n" + " " * indent  #708 (line in Coconut source)
            return f"<{_render_name(_coconut_case_name_4)}{_render_attributes(_coconut_where_before_0, _coconut_where_unique_0)}{'/>' if closed else '>'}"  #703 (line in Coconut source)

        if _coconut.isinstance(token, TokenEndElement):  #709 (line in Coconut source)
            _coconut_case_name_5 = token.name  #709 (line in Coconut source)
            return f"</{_render_name(_coconut_case_name_5)}>"  #709 (line in Coconut source)
        if _coconut.isinstance(token, TokenCDATA):  #710 (line in Coconut source)
            _coconut_case_text_2 = token.text  #710 (line in Coconut source)
            return f"<![CDATA[{_coconut_case_text_2.replace(']]>', ']]]]><![CDATA[>')}]]>"  #710 (line in Coconut source)
        if _coconut.isinstance(token, TokenComment):  #711 (line in Coconut source)
            _coconut_case_text_3 = token.text  #711 (line in Coconut source)
            return f"<!--{_coconut_case_text_3}-->"  #711 (line in Coconut source)
        if _coconut.isinstance(token, TokenInstruction) and _coconut.isinstance(token.instruction, Instruction) and _coconut.bool():  #712 (line in Coconut source)
            target = _coconut.data_fields_tuple(_coconut.fields_of(Instruction)(token.instruction))[0]  #712 (line in Coconut source)
            _coconut_case_text_4 = _coconut.data_fields_tuple(_coconut.fields_of(Instruction)(token.instruction))[1]  #712 (line in Coconut source)
            return f"<?{target} {_coconut_case_text_4}?>"  #712 (line in Coconut source)
        if _coconut.isinstance(token, TokenDoctype):  #713 (line in Coconut source)
            _coconut_case_name_6 = token.name  #713 (line in Coconut source)
            external = token.external  #713 (line in Coconut source)
            return (f"<!DOCTYPE {_coconut_case_name_6}{maybe('', _render_external, external)}>")  #714 (line in Coconut source)
        if _coconut.isinstance(token, TokenXMLDeclaration):  #716 (line in Coconut source)
            _coconut_case_attributes_1 = token.attributes  #716 (line in Coconut source)
            return (f"<?xml{_render_attributes(' ', _coconut_case_attributes_1)}?>")  #717 (line in Coconut source)


        raise _coconut.NotImplementedError  #699 (line in Coconut source)
else:  #699 (line in Coconut source)
    @_coconut_tco  #699 (line in Coconut source)
    @_coconut_match_params('1 token', {"token": 'Token', "return": 'str'})  #699 (line in Coconut source)
    def _render_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #699 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #699 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #699 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #699 (line in Coconut source)
        if not _coconut_match_check_3:  #701 (line in Coconut source)
            if _coconut_match_args_len == 1:  #701 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #701 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, TokenContent):  #701 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is TokenContent and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, TokenContent, 'TokenContent', 1)  #701 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #701 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_38[0]  #701 (line in Coconut source)
                        if not _coconut_match_kwargs:  #701 (line in Coconut source)
                            _coconut_match_check_3 = True  #701 (line in Coconut source)
            if _coconut_match_check_3:  #701 (line in Coconut source)
                content = _coconut_match_set_name_content  #701 (line in Coconut source)

                return _coconut_tail_call_of(_render_content)(_text_escapes, content)  #701 (line in Coconut source)

        if not _coconut_match_check_3:  #702 (line in Coconut source)
            if _coconut_match_args_len == 1:  #702 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #702 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, TokenBeginElement):  #702 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is TokenBeginElement and _coconut.len(_coconut_match_temp_39) == 4 else _coconut_match_data_fields(_coconut_match_temp_39, TokenBeginElement, 'TokenBeginElement', 4)  #702 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #702 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_40[0]  #702 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_40[1]  #702 (line in Coconut source)
                        _coconut_match_set_name_closed = _coconut_match_temp_40[2]  #702 (line in Coconut source)
                        _coconut_match_set_name_indent = _coconut_match_temp_40[3]  #702 (line in Coconut source)
                        if not _coconut_match_kwargs:  #702 (line in Coconut source)
                            _coconut_match_check_3 = True  #702 (line in Coconut source)
            if _coconut_match_check_3:  #702 (line in Coconut source)
                name = _coconut_match_set_name_name  #702 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #702 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #702 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #702 (line in Coconut source)


                _coconut_where_unique_0 = list({key: (key, value) for key, value in reversed(attributes)}.values())[::-1] if len(  #705 (line in Coconut source)
                    {key for key, _ in attributes}  #706 (line in Coconut source)
                    ) < len(attributes) else attributes  #707 (line in Coconut source)
                _coconut_where_before_0 = " " if indent == 0 or len(_coconut_where_unique_0) < 3 else "\n" + " " * indent  #708 (line in Coconut source)
                return f"<{_render_name(name)}{_render_attributes(_coconut_where_before_0, _coconut_where_unique_0)}{'/>' if closed else '>'}"  #703 (line in Coconut source)


        if not _coconut_match_check_3:  #709 (line in Coconut source)
            if _coconut_match_args_len == 1:  #709 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #709 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, TokenEndElement):  #709 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is TokenEndElement and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, TokenEndElement, 'TokenEndElement', 1)  #709 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #709 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_42[0]  #709 (line in Coconut source)
                        if not _coconut_match_kwargs:  #709 (line in Coconut source)
                            _coconut_match_check_3 = True  #709 (line in Coconut source)
            if _coconut_match_check_3:  #709 (line in Coconut source)
                name = _coconut_match_set_name_name  #709 (line in Coconut source)

                return f"</{_render_name(name)}>"  #709 (line in Coconut source)

        if not _coconut_match_check_3:  #710 (line in Coconut source)
            if _coconut_match_args_len == 1:  #710 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #710 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, TokenCDATA):  #710 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is TokenCDATA and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, TokenCDATA, 'TokenCDATA', 1)  #710 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #710 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_44[0]  #710 (line in Coconut source)
                        if not _coconut_match_kwargs:  #710 (line in Coconut source)
                            _coconut_match_check_3 = True  #710 (line in Coconut source)
            if _coconut_match_check_3:  #710 (line in Coconut source)
                text = _coconut_match_set_name_text  #710 (line in Coconut source)

                return f"<![CDATA[{text.replace(']]>', ']]]]><![CDATA[>')}]]>"  #710 (line in Coconut source)

        if not _coconut_match_check_3:  #711 (line in Coconut source)
            if _coconut_match_args_len == 1:  #711 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #711 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, TokenComment):  #711 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is TokenComment and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, TokenComment, 'TokenComment', 1)  #711 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #711 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_46[0]  #711 (line in Coconut source)
                        if not _coconut_match_kwargs:  #711 (line in Coconut source)
                            _coconut_match_check_3 = True  #711 (line in Coconut source)
            if _coconut_match_check_3:  #711 (line in Coconut source)
                text = _coconut_match_set_name_text  #711 (line in Coconut source)

                return f"<!--{text}-->"  #711 (line in Coconut source)

        if not _coconut_match_check_3:  #712 (line in Coconut source)
            if _coconut_match_args_len == 1:  #712 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #712 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, TokenInstruction):  #712 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is TokenInstruction and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, TokenInstruction, 'TokenInstruction', 1)  #712 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #712 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[0]  #712 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, Instruction if TYPE_CHECKING or _coconut_type(Instruction) is _coconut_type else _coconut_checkable(Instruction)):  #712 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Instruction, 'Instruction', 2)  # type: _coconut_matched_fields  #712 (line in Coconut source)
                            if _coconut_match_temp_50 is not None:  #712 (line in Coconut source)
                                _coconut_match_set_name_target = _coconut_match_temp_50[0]  #712 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_50[1]  #712 (line in Coconut source)
                                if not _coconut_match_kwargs:  #712 (line in Coconut source)
                                    _coconut_match_check_3 = True  #712 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #712 (line in Coconut source)
                                _coconut_match_check_3 = None  #712 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_49, Instruction, 'Instruction', 2, ())  #712 (line in Coconut source)
            if _coconut_match_check_3:  #712 (line in Coconut source)
                target = _coconut_match_set_name_target  #712 (line in Coconut source)
                text = _coconut_match_set_name_text  #712 (line in Coconut source)

                return f"<?{target} {text}?>"  #712 (line in Coconut source)

        if not _coconut_match_check_3:  #713 (line in Coconut source)
            if _coconut_match_args_len == 1:  #713 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #713 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, TokenDoctype):  #713 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is TokenDoctype and _coconut.len(_coconut_match_temp_51) == 3 else _coconut_match_data_fields(_coconut_match_temp_51, TokenDoctype, 'TokenDoctype', 3)  #713 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #713 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_52[0]  #713 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_52[1]  #713 (line in Coconut source)
                        if not _coconut_match_kwargs:  #713 (line in Coconut source)
                            _coconut_match_check_3 = True  #713 (line in Coconut source)
            if _coconut_match_check_3:  #713 (line in Coconut source)
                name = _coconut_match_set_name_name  #713 (line in Coconut source)
                external = _coconut_match_set_name_external  #713 (line in Coconut source)

                return (f"<!DOCTYPE {name}{maybe('', _render_external, external)}>")  #714 (line in Coconut source)

        if not _coconut_match_check_3:  #716 (line in Coconut source)
            if _coconut_match_args_len == 1:  #716 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #716 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, TokenXMLDeclaration):  #716 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is TokenXMLDeclaration and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, TokenXMLDeclaration, 'TokenXMLDeclaration', 1)  #716 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #716 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_54[0]  #716 (line in Coconut source)
                        if not _coconut_match_kwargs:  #716 (line in Coconut source)
                            _coconut_match_check_3 = True  #716 (line in Coconut source)
            if _coconut_match_check_3:  #716 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #716 (line in Coconut source)

                return (f"<?xml{_render_attributes(' ', attributes)}?>")  #717 (line in Coconut source)



        if not _coconut_match_check_3:  #699 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_token', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #699 (line in Coconut source)




if TYPE_CHECKING:  #721 (line in Coconut source)
    def _render_external(external: ExternalID) -> str:  #721 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #721 (line in Coconut source)
            if _coconut.isinstance(external, _coconut.unhandled_data_type(SystemID, 1)[0] or SystemID) or _coconut.isinstance(external, _coconut.unhandled_data_type(PublicID, 2)[0] or PublicID):  #721 (line in Coconut source)
                pass  #721 (line in Coconut source)
            else:  #721 (line in Coconut source)
                _coconut.match_must_be_total(external)  #721 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, SystemID, 'SystemID', 1)  # type: _coconut_matched_fields  #723 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, PublicID, 'PublicID', 2)  # type: _coconut_matched_fields  #724 (line in Coconut source)
        if _coconut.isinstance(external, SystemID):  #723 (line in Coconut source)
            _coconut_case_uri_0 = _coconut.data_fields_tuple(_coconut.fields_of(SystemID)(external))[0]  #723 (line in Coconut source)
            return f' SYSTEM "{_coconut_case_uri_0}"'  #723 (line in Coconut source)
        if _coconut.isinstance(external, PublicID):  #724 (line in Coconut source)
            public = _coconut.data_fields_tuple(_coconut.fields_of(PublicID)(external))[0]  #724 (line in Coconut source)
            _coconut_case_uri_1 = _coconut.data_fields_tuple(_coconut.fields_of(PublicID)(external))[1]  #724 (line in Coconut source)
            return f' PUBLIC "{public}" "{_coconut_case_uri_1}"'  #724 (line in Coconut source)


        # Tokens from events. The state is the namespaces of the elements that are open, how many there
        # are, and an element that's about to begin, because if it ends right away it's written <a/>:


        raise _coconut.NotImplementedError  #721 (line in Coconut source)
else:  #721 (line in Coconut source)
    @_coconut_match_params('1 external', {"external": 'ExternalID', "return": 'str'})  #721 (line in Coconut source)
    def _render_external(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #721 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #721 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #721 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #721 (line in Coconut source)
        if not _coconut_match_check_4:  #723 (line in Coconut source)
            if _coconut_match_args_len == 1:  #723 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #723 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, SystemID if TYPE_CHECKING or _coconut_type(SystemID) is _coconut_type else _coconut_checkable(SystemID)):  #723 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, SystemID, 'SystemID', 1)  # type: _coconut_matched_fields  #723 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #723 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_56[0]  #723 (line in Coconut source)
                        if not _coconut_match_kwargs:  #723 (line in Coconut source)
                            _coconut_match_check_4 = True  #723 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_56 is None:  #723 (line in Coconut source)
                        _coconut_match_check_4 = None  #723 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_55, SystemID, 'SystemID', 1, ())  #723 (line in Coconut source)
            if _coconut_match_check_4:  #723 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #723 (line in Coconut source)

                return f' SYSTEM "{uri}"'  #723 (line in Coconut source)

        if not _coconut_match_check_4:  #724 (line in Coconut source)
            if _coconut_match_args_len == 1:  #724 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #724 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, PublicID if TYPE_CHECKING or _coconut_type(PublicID) is _coconut_type else _coconut_checkable(PublicID)):  #724 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, PublicID, 'PublicID', 2)  # type: _coconut_matched_fields  #724 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #724 (line in Coconut source)
                        _coconut_match_set_name_public = _coconut_match_temp_58[0]  #724 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_58[1]  #724 (line in Coconut source)
                        if not _coconut_match_kwargs:  #724 (line in Coconut source)
                            _coconut_match_check_4 = True  #724 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #724 (line in Coconut source)
                        _coconut_match_check_4 = None  #724 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_57, PublicID, 'PublicID', 2, ())  #724 (line in Coconut source)
            if _coconut_match_check_4:  #724 (line in Coconut source)
                public = _coconut_match_set_name_public  #724 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #724 (line in Coconut source)

                return f' PUBLIC "{public}" "{uri}"'  #724 (line in Coconut source)







        if not _coconut_match_check_4:  #721 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_external', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #721 (line in Coconut source)




class _Writing(_coconut.NamedTuple("_Writing", [("levels", 'T.Any'), ("depth", 'int'), ("beginning", '_coconut.typing.Optional[EventBeginElement]')])):  #731 (line in Coconut source)
    __slots__ = ()  #731 (line in Coconut source)
    _coconut_is_data = True  #731 (line in Coconut source)
    __match_args__ = ('levels', 'depth', 'beginning')  #731 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #731 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #731 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #731 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #731 (line in Coconut source)
    def __eq__(self, other):  #731 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #731 (line in Coconut source)
    def __hash__(self):  #731 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #731 (line in Coconut source)
    if not TYPE_CHECKING:  #731 (line in Coconut source)
        levels: T.Any  #731 (line in Coconut source)
        depth: int  #731 (line in Coconut source)
        beginning: _coconut.typing.Optional[EventBeginElement]  #731 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #731 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #731 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #731 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #731 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #731 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (levels, depth, beginning,) = _coconut.data_field_getters(3)  #731 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #731 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('levels', 'depth', 'beginning'))  #731 (line in Coconut source)


_no_writing = _Writing((), 0, None)  #734 (line in Coconut source)
_xml_declaration_token = TokenXMLDeclaration([  #735 (line in Coconut source)
    (("", "version"), [ContentText("1.0"),]),  #736 (line in Coconut source)
    (("", "encoding"), [ContentText("UTF-8"),])])  #737 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def _render_event(  #741 (line in Coconut source)
    settings: RenderSettings,  #742 (line in Coconut source)
    state: _Writing,  #743 (line in Coconut source)
    event: _coconut.typing.Optional[Event]) -> (  #744 (line in Coconut source)
    _coconut.typing.Tuple[_Writing, T.List[str]]):  #745 (line in Coconut source)
    if state.beginning is None:  #746 (line in Coconut source)
        return _coconut_tail_call_of(_render_next)(settings, state, event)  #747 (line in Coconut source)
    closed = (isinstance)(event, EventEndElement) and event.name == state.beginning.name  #748 (line in Coconut source)
    token, level = _begin_token(settings, state, state.beginning, closed)  #749 (line in Coconut source)
    written = _render_token(token)  #750 (line in Coconut source)
    if closed:  #751 (line in Coconut source)
        return (state._replace(beginning=None), [written,])  #752 (line in Coconut source)
    new_state, following = _render_next(  #753 (line in Coconut source)
        settings, _Writing((level, state.levels), state.depth + 1, None), event)  #754 (line in Coconut source)
    return (new_state, [written, *following])  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_event)  #741 (line in Coconut source)


if TYPE_CHECKING:  #759 (line in Coconut source)
    def _render_next(settings: RenderSettings, state: _Writing, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Writing, T.List[str]]):  #759 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #765 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #770 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #776 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #782 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #783 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #784 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, EventBeginDoctype, 'EventBeginDoctype', 2)  # type: _coconut_matched_fields  #787 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #790 (line in Coconut source)
        if _coconut.isinstance(event, EventBeginElement):  #768 (line in Coconut source)
            _coconut_case_event_0 = event  #769 (line in Coconut source)
            return (state._replace(beginning=_coconut_case_event_0), [])  #769 (line in Coconut source)
        if _coconut.isinstance(event, EventContent):  #770 (line in Coconut source)
            content = _coconut.data_fields_tuple(_coconut.fields_of(EventContent)(event))[0]  #770 (line in Coconut source)
            _coconut_where_token_0 = (  #771 (line in Coconut source)
                TokenCDATA(content[0])  #772 (line in Coconut source)
                if settings.rsUseCDATA(content)  #773 (line in Coconut source)
                else TokenContent(content))  #774 (line in Coconut source)
            return (state, [_render_token(_coconut_where_token_0),])  #770 (line in Coconut source)

        if _coconut.isinstance(event, EventEndElement):  #776 (line in Coconut source)
            _coconut_case_name_7 = _coconut.data_fields_tuple(_coconut.fields_of(EventEndElement)(event))[0]  #776 (line in Coconut source)
            level, outer = state.levels or (_top, ())  #777 (line in Coconut source)
            return (  #778 (line in Coconut source)
                _Writing(outer, state.depth - 1, None),  #779 (line in Coconut source)
                [_render_token(TokenEndElement(_from_name(level, _coconut_case_name_7))),])  #780 (line in Coconut source)
        if _coconut.isinstance(event, EventComment):  #782 (line in Coconut source)
            _coconut_case_text_5 = _coconut.data_fields_tuple(_coconut.fields_of(EventComment)(event))[0]  #782 (line in Coconut source)
            return (state, [_render_token(TokenComment(_coconut_case_text_5)),])  #782 (line in Coconut source)
        if _coconut.isinstance(event, EventCDATA):  #783 (line in Coconut source)
            _coconut_case_text_6 = _coconut.data_fields_tuple(_coconut.fields_of(EventCDATA)(event))[0]  #783 (line in Coconut source)
            return (state, [_render_token(TokenCDATA(_coconut_case_text_6)),])  #783 (line in Coconut source)
        if _coconut.isinstance(event, EventInstruction):  #784 (line in Coconut source)
            instruction = _coconut.data_fields_tuple(_coconut.fields_of(EventInstruction)(event))[0]  #784 (line in Coconut source)
            return (state, [_render_token(TokenInstruction(instruction)),])  #785 (line in Coconut source)
        if _coconut.isinstance(event, EventBeginDoctype):  #787 (line in Coconut source)
            _coconut_case_name_8 = _coconut.data_fields_tuple(_coconut.fields_of(EventBeginDoctype)(event))[0]  #787 (line in Coconut source)
            external = _coconut.data_fields_tuple(_coconut.fields_of(EventBeginDoctype)(event))[1]  #787 (line in Coconut source)
            return (state, [_render_token(TokenDoctype(_coconut_case_name_8, external, [])),])  #788 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(EventBeginDocument, _coconut.typing.cast(EventBeginDocument, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #790 (line in Coconut source)
        if _coconut.is_instance(event, _coconut_case_instance_0):  #791 (line in Coconut source)
            return (state,  #791 (line in Coconut source)
                [_render_token(_xml_declaration_token),] if settings.rsXMLDeclaration else [])  #792 (line in Coconut source)
        return (state, [])  #794 (line in Coconut source)


# (here, a level's prefixes are from namespaces to prefixes)


else:  #759 (line in Coconut source)
    @_coconut_match_params('0 settings, state, event', {"settings": 'RenderSettings', "state": '_Writing', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Writing, T.List[str]])'})  #759 (line in Coconut source)
    def _render_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #759 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #759 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #759 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #759 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #759 (line in Coconut source)
        if not _coconut_match_check_5:  #765 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #765 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("event" in _coconut_match_kwargs)):  #765 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #765 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("event")  #765 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60,  #765 (line in Coconut source)
                    EventBeginElement if TYPE_CHECKING or _coconut_type(EventBeginElement) is _coconut_type else _coconut_checkable(EventBeginElement)):  #768 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_59  #765 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_60  #765 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #765 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #765 (line in Coconut source)
                        if not _coconut_match_kwargs:  #765 (line in Coconut source)
                            _coconut_match_check_5 = True  #765 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #765 (line in Coconut source)
                        _coconut_match_check_5 = None  #765 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_60, EventBeginElement, 'EventBeginElement', 2, ())  #765 (line in Coconut source)
            if _coconut_match_check_5:  #765 (line in Coconut source)
                state = _coconut_match_set_name_state  #765 (line in Coconut source)
                event = _coconut_match_set_name_event  #765 (line in Coconut source)

                return (state._replace(beginning=event), [])  #769 (line in Coconut source)

        if not _coconut_match_check_5:  #770 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #770 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #770 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #770 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #770 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2]  #770 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, EventContent if TYPE_CHECKING or _coconut_type(EventContent) is _coconut_type else _coconut_checkable(EventContent)):  #770 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #770 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #770 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_63[0]  #770 (line in Coconut source)
                        if not _coconut_match_kwargs:  #770 (line in Coconut source)
                            _coconut_match_check_5 = True  #770 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #770 (line in Coconut source)
                        _coconut_match_check_5 = None  #770 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_62, EventContent, 'EventContent', 1, ())  #770 (line in Coconut source)
            if _coconut_match_check_5:  #770 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #770 (line in Coconut source)
                state = _coconut_match_set_name_state  #770 (line in Coconut source)
                content = _coconut_match_set_name_content  #770 (line in Coconut source)

                _coconut_where_token_0 = (TokenCDATA(content[0])  #772 (line in Coconut source)
                    if settings.rsUseCDATA(content)  #773 (line in Coconut source)
                    else TokenContent(content))  #774 (line in Coconut source)
                return (state, [_render_token(_coconut_where_token_0),])  #770 (line in Coconut source)


        if not _coconut_match_check_5:  #776 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #776 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #776 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #776 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2]  #776 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, EventEndElement if TYPE_CHECKING or _coconut_type(EventEndElement) is _coconut_type else _coconut_checkable(EventEndElement)):  #776 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #776 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #776 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_65[0]  #776 (line in Coconut source)
                        if not _coconut_match_kwargs:  #776 (line in Coconut source)
                            _coconut_match_check_5 = True  #776 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #776 (line in Coconut source)
                        _coconut_match_check_5 = None  #776 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_64, EventEndElement, 'EventEndElement', 1, ())  #776 (line in Coconut source)
            if _coconut_match_check_5:  #776 (line in Coconut source)
                state = _coconut_match_set_name_state  #776 (line in Coconut source)
                name = _coconut_match_set_name_name  #776 (line in Coconut source)

                level, outer = state.levels or (_top, ())  #777 (line in Coconut source)
                return (_Writing(outer, state.depth - 1, None),  #779 (line in Coconut source)
                    [_render_token(TokenEndElement(_from_name(level, name))),])  #780 (line in Coconut source)

        if not _coconut_match_check_5:  #782 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #782 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #782 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #782 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2]  #782 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, EventComment if TYPE_CHECKING or _coconut_type(EventComment) is _coconut_type else _coconut_checkable(EventComment)):  #782 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #782 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #782 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_67[0]  #782 (line in Coconut source)
                        if not _coconut_match_kwargs:  #782 (line in Coconut source)
                            _coconut_match_check_5 = True  #782 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #782 (line in Coconut source)
                        _coconut_match_check_5 = None  #782 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_66, EventComment, 'EventComment', 1, ())  #782 (line in Coconut source)
            if _coconut_match_check_5:  #782 (line in Coconut source)
                state = _coconut_match_set_name_state  #782 (line in Coconut source)
                text = _coconut_match_set_name_text  #782 (line in Coconut source)

                return (state, [_render_token(TokenComment(text)),])  #782 (line in Coconut source)

        if not _coconut_match_check_5:  #783 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #783 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #783 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #783 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2]  #783 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, EventCDATA if TYPE_CHECKING or _coconut_type(EventCDATA) is _coconut_type else _coconut_checkable(EventCDATA)):  #783 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #783 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #783 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_69[0]  #783 (line in Coconut source)
                        if not _coconut_match_kwargs:  #783 (line in Coconut source)
                            _coconut_match_check_5 = True  #783 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #783 (line in Coconut source)
                        _coconut_match_check_5 = None  #783 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_68, EventCDATA, 'EventCDATA', 1, ())  #783 (line in Coconut source)
            if _coconut_match_check_5:  #783 (line in Coconut source)
                state = _coconut_match_set_name_state  #783 (line in Coconut source)
                text = _coconut_match_set_name_text  #783 (line in Coconut source)

                return (state, [_render_token(TokenCDATA(text)),])  #783 (line in Coconut source)

        if not _coconut_match_check_5:  #784 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #784 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #784 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #784 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[2]  #784 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, EventInstruction if TYPE_CHECKING or _coconut_type(EventInstruction) is _coconut_type else _coconut_checkable(EventInstruction)):  #784 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #784 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #784 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_71[0]  #784 (line in Coconut source)
                        if not _coconut_match_kwargs:  #784 (line in Coconut source)
                            _coconut_match_check_5 = True  #784 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_71 is None:  #784 (line in Coconut source)
                        _coconut_match_check_5 = None  #784 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_70, EventInstruction, 'EventInstruction', 1, ())  #784 (line in Coconut source)
            if _coconut_match_check_5:  #784 (line in Coconut source)
                state = _coconut_match_set_name_state  #784 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #784 (line in Coconut source)

                return (state, [_render_token(TokenInstruction(instruction)),])  #785 (line in Coconut source)

        if not _coconut_match_check_5:  #787 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #787 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #787 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #787 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2]  #787 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, EventBeginDoctype if TYPE_CHECKING or _coconut_type(EventBeginDoctype) is _coconut_type else _coconut_checkable(EventBeginDoctype)):  #787 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, EventBeginDoctype, 'EventBeginDoctype', 2)  # type: _coconut_matched_fields  #787 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #787 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_73[0]  #787 (line in Coconut source)
                        _coconut_match_set_name_external = _coconut_match_temp_73[1]  #787 (line in Coconut source)
                        if not _coconut_match_kwargs:  #787 (line in Coconut source)
                            _coconut_match_check_5 = True  #787 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_73 is None:  #787 (line in Coconut source)
                        _coconut_match_check_5 = None  #787 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_72, EventBeginDoctype, 'EventBeginDoctype', 2, ())  #787 (line in Coconut source)
            if _coconut_match_check_5:  #787 (line in Coconut source)
                state = _coconut_match_set_name_state  #787 (line in Coconut source)
                name = _coconut_match_set_name_name  #787 (line in Coconut source)
                external = _coconut_match_set_name_external  #787 (line in Coconut source)

                return (state, [_render_token(TokenDoctype(name, external, [])),])  #788 (line in Coconut source)

        if not _coconut_match_check_5:  #790 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #790 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("settings" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #790 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #790 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #790 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2]  #790 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, EventBeginDocument if TYPE_CHECKING or _coconut_type(EventBeginDocument) is _coconut_type else _coconut_checkable(EventBeginDocument)):  #790 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #790 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #790 (line in Coconut source)
                        if not _coconut_match_kwargs:  #790 (line in Coconut source)
                            _coconut_match_check_5 = True  #790 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_75 is None:  #790 (line in Coconut source)
                        _coconut_match_check_5 = None  #790 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_74, EventBeginDocument, 'EventBeginDocument', 0, ())  #790 (line in Coconut source)
            if _coconut_match_check_5:  #790 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #790 (line in Coconut source)
                state = _coconut_match_set_name_state  #790 (line in Coconut source)

                return (state,  #791 (line in Coconut source)
                    [_render_token(_xml_declaration_token),] if settings.rsXMLDeclaration else [])  #792 (line in Coconut source)

        if not _coconut_match_check_5:  #794 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #794 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #794 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #794 (line in Coconut source)
                if not _coconut_match_kwargs:  #794 (line in Coconut source)
                    _coconut_match_check_5 = True  #794 (line in Coconut source)
            if _coconut_match_check_5:  #794 (line in Coconut source)
                state = _coconut_match_set_name_state  #794 (line in Coconut source)

                return (state, [])  #794 (line in Coconut source)






        if not _coconut_match_check_5:  #759 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_next', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_4)  #759 (line in Coconut source)




def _from_name(level: _Level, name: Name) -> _TName:  #800 (line in Coconut source)
    """How to write the name of an element whose namespace has been declared."""  #801 (line in Coconut source)
    local, namespace = name.nameLocalName, name.nameNamespace  #802 (line in Coconut source)
    if namespace == Just(_XML_NAMESPACE):  #803 (line in Coconut source)
        return ("xml", local)  #804 (line in Coconut source)
    if (isinstance)(namespace, Just) and namespace != level.default:  #805 (line in Coconut source)
        return (level.prefixes[namespace.x], local)  #806 (line in Coconut source)
    return ("", local)  #807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_name)  #800 (line in Coconut source)


def _begin_token(  #810 (line in Coconut source)
    settings: RenderSettings,  #811 (line in Coconut source)
    state: _Writing,  #812 (line in Coconut source)
    event: EventBeginElement,  #813 (line in Coconut source)
    closed: bool) -> (  #814 (line in Coconut source)
    _coconut.typing.Tuple[Token, _Level]):  #815 (line in Coconut source)
    outer = state.levels[0] if state.levels else _top  #816 (line in Coconut source)
    own_level, name, own = _begin_name(outer, event.name)  #817 (line in Coconut source)
    unique = list(  #818 (line in Coconut source)
        {key: (key, value) for key, value in reversed(event.attributes)}.items())  #819 (line in Coconut source)
    level, attributes = reduce(  #821 (line in Coconut source)
        _add_attribute, [attribute for _, attribute in unique], (own_level, own))  #822 (line in Coconut source)
    present = {key for key, _ in attributes}  #824 (line in Coconut source)
    # (the settings' namespaces are declared by the root)
    added = [] if state.levels else [  #826 (line in Coconut source)
        (prefix, uri)  #827 (line in Coconut source)
        for prefix, uri in settings.rsNamespaces  #828 (line in Coconut source)
        if ("xmlns", prefix) not in present]  #829 (line in Coconut source)
    declared: T.List[_TAttribute] = [  #831 (line in Coconut source)
        (("xmlns", prefix), [ContentText(uri),]) for prefix, uri in added]  #832 (line in Coconut source)
    return (  #834 (line in Coconut source)
        TokenBeginElement(  #835 (line in Coconut source)
            name,  #836 (line in Coconut source)
            declared + attributes,  #837 (line in Coconut source)
            closed,  #838 (line in Coconut source)
            2 + 4 * state.depth if settings.rsPretty else 0),  #839 (line in Coconut source)
        level._replace(  #841 (line in Coconut source)
            prefixes={**{uri: prefix for prefix, uri in added}, **level.prefixes}  #842 (line in Coconut source)
        ) if added else level)  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin_token)  #810 (line in Coconut source)


def _begin_name(level: _Level, name: Name) -> (_coconut.typing.Tuple[_Level, _TName, T.List[_TAttribute]]):  #847 (line in Coconut source)
    """How to write an element's name, and what that has to declare."""  #848 (line in Coconut source)
    local, namespace, prefix = name.nameLocalName, name.nameNamespace, name.namePrefix  #849 (line in Coconut source)
    if namespace == Just(_XML_NAMESPACE):  #850 (line in Coconut source)
        return (level, ("xml", local), [])  #851 (line in Coconut source)
    if namespace == level.default:  #852 (line in Coconut source)
        return (level, ("", local), [])  #853 (line in Coconut source)
    if not (isinstance)(namespace, Just):  #854 (line in Coconut source)
        return (level._replace(default=nothing), ("", local), [(("", "xmlns"), []),])  #855 (line in Coconut source)
    uri = namespace.x  #856 (line in Coconut source)
    if not (isinstance)(prefix, Just):  #857 (line in Coconut source)
        return (  #858 (line in Coconut source)
            level._replace(default=namespace),  #859 (line in Coconut source)
            ("", local),  #860 (line in Coconut source)
            [(("", "xmlns"), [ContentText(uri),]),])  #861 (line in Coconut source)
    if level.prefixes.get(uri) == prefix.x:  #863 (line in Coconut source)
        return (level, (prefix.x, local), [])  #864 (line in Coconut source)
    return (  #865 (line in Coconut source)
        level._replace(prefixes={**level.prefixes, uri: prefix.x}),  #866 (line in Coconut source)
        (prefix.x, local),  #867 (line in Coconut source)
        [(("xmlns", prefix.x), [ContentText(uri),]),])  #868 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin_name)  #847 (line in Coconut source)


def _add_attribute(  #872 (line in Coconut source)
    at: (_coconut.typing.Tuple[_Level, T.List[_TAttribute]]),  #873 (line in Coconut source)
    attribute: (_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])) -> (  #874 (line in Coconut source)
    _coconut.typing.Tuple[_Level, T.List[_TAttribute]]):  #875 (line in Coconut source)
    """Puts an attribute before the others, and what it has to declare before that."""  #876 (line in Coconut source)
    (level, attributes), (name, value) = at, attribute  #877 (line in Coconut source)
    if not (isinstance)(name.nameNamespace, Just):  #878 (line in Coconut source)
        return (level, [(_split_name(name.nameLocalName), list(value)), *attributes])  #879 (line in Coconut source)
    uri = name.nameNamespace.x  #880 (line in Coconut source)
    if uri == _XML_NAMESPACE:  #881 (line in Coconut source)
        return (level, [(("xml", name.nameLocalName), list(value)), *attributes])  #882 (line in Coconut source)
    if uri in level.prefixes:  #883 (line in Coconut source)
        return (  #884 (line in Coconut source)
            level,  #885 (line in Coconut source)
            [((level.prefixes[uri], name.nameLocalName), list(value)), *attributes])  #886 (line in Coconut source)
    prefix = _unused(maybe("ns", ident, name.namePrefix), set(level.prefixes.values()))  #888 (line in Coconut source)
    return (  #889 (line in Coconut source)
        level._replace(prefixes={**level.prefixes, uri: prefix}), [  #890 (line in Coconut source)
            (("xmlns", prefix), [ContentText(uri),]),  #892 (line in Coconut source)
            ((prefix, name.nameLocalName), list(value)),  #893 (line in Coconut source)
            *attributes])  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_attribute)  #872 (line in Coconut source)


@_coconut_tco  #899 (line in Coconut source)
def _unused(prefix: str, used: T.Set[str]) -> str:  #899 (line in Coconut source)
    while True:  #899 (line in Coconut source)
        if prefix in used:  #900 (line in Coconut source)
            try:  #900 (line in Coconut source)
                _coconut_tre_check_0 = _unused is _coconut_recursive_func_2  #900 (line in Coconut source)
            except _coconut.NameError:  #900 (line in Coconut source)
                _coconut_tre_check_0 = False  #900 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #900 (line in Coconut source)
                (prefix, used,) = (prefix + "_", used,)  #900 (line in Coconut source)
                continue  #900 (line in Coconut source)
            else:  #900 (line in Coconut source)
                return _coconut_tail_call_of(_unused)(prefix + "_", used)  #900 (line in Coconut source)
        return prefix  #900 (line in Coconut source)
        return None  #899 (line in Coconut source)






_coconut_recursive_func_2 = _unused  #899 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unused)  #899 (line in Coconut source)


# Events on lines of their own. The state is how many elements are open, and what's waiting to
# see what comes next: an element that's beginning, or some text:
class _Layout(_coconut.NamedTuple("_Layout", [("level", 'int'), ("beginning", '_coconut.typing.Optional[EventBeginElement]'), ("contents", 'T.Tuple[Content, ...]')])):  #908 (line in Coconut source)
    __slots__ = ()  #908 (line in Coconut source)
    _coconut_is_data = True  #908 (line in Coconut source)
    __match_args__ = ('level', 'beginning', 'contents')  #908 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #908 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #908 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #908 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #908 (line in Coconut source)
    def __eq__(self, other):  #908 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #908 (line in Coconut source)
    def __hash__(self):  #908 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #908 (line in Coconut source)
    if not TYPE_CHECKING:  #908 (line in Coconut source)
        level: int  #908 (line in Coconut source)
        beginning: _coconut.typing.Optional[EventBeginElement]  #908 (line in Coconut source)
        contents: T.Tuple[Content, ...]  #908 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #908 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #908 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #908 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #908 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #908 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, beginning, contents,) = _coconut.data_field_getters(3)  #908 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #908 (line in Coconut source)
    def __new__(cls,  #908 (line in Coconut source)
        level: int,  #909 (line in Coconut source)
        beginning: _coconut.typing.Optional[EventBeginElement]=None,  #910 (line in Coconut source)
        contents: T.Tuple[Content, ...]=()):  #911 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (level, beginning, contents))  #908 (line in Coconut source)
    if not TYPE_CHECKING:  #908 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #908 (line in Coconut source)
        _field_defaults = {"beginning": __new__.__defaults__[0], "contents": __new__.__defaults__[1]}  #908 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'beginning', 'contents'))  #908 (line in Coconut source)


_no_layout = _Layout(0)  #915 (line in Coconut source)
_newline = EventContent(ContentText("\n"))  #916 (line in Coconut source)


def _indented(level: int, events: _coconut.typing.Sequence[Event]) -> T.List[Event]:  #919 (line in Coconut source)
    return [EventContent(ContentText("    " * level)), *events, _newline]  #920 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #919 (line in Coconut source)


def _words(text: str) -> str:  #924 (line in Coconut source)
    return " ".join(text.split())  #924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #924 (line in Coconut source)


if TYPE_CHECKING:  #927 (line in Coconut source)
    def _tidied(content: Content) -> T.List[Event]:  #927 (line in Coconut source)
        """Text with its spaces and newlines each as one space, unless there's nothing else."""  #927 (line in Coconut source)

        _coconut_case_fields_15 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #930 (line in Coconut source)
        if _coconut.isinstance(content, ContentText):  #931 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(ContentText)(content))[0]  #931 (line in Coconut source)
            return [EventContent(ContentText(words)) for words in [_words(text),] if words]  #931 (line in Coconut source)
        return [EventContent(content),]  #933 (line in Coconut source)


else:  #927 (line in Coconut source)
    @_coconut_match_params('0 content', {"content": 'Content', "return": 'T.List[Event]'})  #927 (line in Coconut source)
    def _tidied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #927 (line in Coconut source)
        """Text with its spaces and newlines each as one space, unless there's nothing else."""  #927 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #927 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #927 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #927 (line in Coconut source)
        if not _coconut_match_check_6:  #930 (line in Coconut source)
            if _coconut_match_args_len == 1:  #930 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #930 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, ContentText if TYPE_CHECKING or _coconut_type(ContentText) is _coconut_type else _coconut_checkable(ContentText)):  #930 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #930 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #930 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_77[0]  #930 (line in Coconut source)
                        if not _coconut_match_kwargs:  #930 (line in Coconut source)
                            _coconut_match_check_6 = True  #930 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_77 is None:  #930 (line in Coconut source)
                        _coconut_match_check_6 = None  #930 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_76, ContentText, 'ContentText', 1, ())  #930 (line in Coconut source)
            if _coconut_match_check_6:  #930 (line in Coconut source)
                text = _coconut_match_set_name_text  #930 (line in Coconut source)

                return [EventContent(ContentText(words)) for words in [_words(text),] if words]  #931 (line in Coconut source)

        if not _coconut_match_check_6:  #933 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("content" in _coconut_match_kwargs)):  #933 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("content")  #933 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_78  #933 (line in Coconut source)
                if not _coconut_match_kwargs:  #933 (line in Coconut source)
                    _coconut_match_check_6 = True  #933 (line in Coconut source)
            if _coconut_match_check_6:  #933 (line in Coconut source)
                content = _coconut_match_set_name_content  #933 (line in Coconut source)

                return [EventContent(content),]  #933 (line in Coconut source)



        if not _coconut_match_check_6:  #927 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tidied', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_5)  #927 (line in Coconut source)




if TYPE_CHECKING:  #936 (line in Coconut source)
    @_coconut_tco  #936 (line in Coconut source)
    def _prettify(state: _Layout, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Layout, T.List[Event]]):  #936 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #936 (line in Coconut source)
            if _coconut.isinstance(state, _Layout):  #936 (line in Coconut source)
                pass  #936 (line in Coconut source)
            else:  #936 (line in Coconut source)
                _coconut.match_must_be_total(state)  #936 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #938 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #941 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #949 (line in Coconut source)
        if _coconut.isinstance(event, EventContent):  #938 (line in Coconut source)
            _coconut_case_content_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventContent)(event))[0]  #938 (line in Coconut source)
            if state.beginning is None:  #938 (line in Coconut source)
                return (state._replace(contents=(*state.contents, _coconut_case_content_0)), [])  #939 (line in Coconut source)
        if _coconut.isinstance(event, EventCDATA):  #941 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(EventCDATA)(event))[0]  #941 (line in Coconut source)
            if state.beginning is None:  #941 (line in Coconut source)
                return (state._replace(contents=(*state.contents, ContentText(text))), [])  #942 (line in Coconut source)
        if state.contents:  #943 (line in Coconut source)
            _coconut_where_tidied_0 = [tidy for content in state.contents for tidy in _tidied(content)]  #946 (line in Coconut source)
            _coconut_where_new_state_0, _coconut_where_events_0 = _prettify_next(state.level, event)  #947 (line in Coconut source)
            return (_coconut_where_new_state_0, [*(_indented(state.level, _coconut_where_tidied_0) if _coconut_where_tidied_0 else []), *_coconut_where_events_0])  #944 (line in Coconut source)

        if _coconut.isinstance(state, _Layout) and state.beginning is None and _coconut.bool():  #948 (line in Coconut source)
            _coconut_case_event_1 = _coconut_sentinel  #948 (line in Coconut source)
            _coconut_case_level_2 = state.level  #948 (line in Coconut source)
            return _prettify_next(_coconut_case_level_2, _coconut_case_event_1)  #948 (line in Coconut source)
        if _coconut.isinstance(state, _Layout) and _coconut.isinstance(event, EventEndElement):  #949 (line in Coconut source)
            _coconut_case_beginning_0 = _coconut_sentinel  #949 (line in Coconut source)
            _coconut_case_level_3 = state.level  #949 (line in Coconut source)
            _coconut_case_event_2 = event  #949 (line in Coconut source)
            return (_Layout(_coconut_case_level_3), _indented(_coconut_case_level_3, [_coconut_case_beginning_0, _coconut_case_event_2]))  #950 (line in Coconut source)
        if _coconut.isinstance(state, _Layout):  #951 (line in Coconut source)
            _coconut_case_beginning_1 = _coconut_case_event_3 = _coconut_sentinel  #951 (line in Coconut source)
            _coconut_case_level_4 = state.level  #952 (line in Coconut source)
            _coconut_where_new_state_1, _coconut_where_events_1 = _prettify(_Layout(_coconut_case_level_4 + 1), _coconut_case_event_3)  #954 (line in Coconut source)


            return (_coconut_where_new_state_1, [*_indented(_coconut_case_level_4, [_coconut_case_beginning_1,]), *_coconut_where_events_1])  #952 (line in Coconut source)

        raise _coconut.NotImplementedError  #936 (line in Coconut source)
else:  #936 (line in Coconut source)
    @_coconut_tco  #936 (line in Coconut source)
    @_coconut_match_params('0 state, event', {"state": '_Layout', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Layout, T.List[Event]])'})  #936 (line in Coconut source)
    def _prettify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #936 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #936 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #936 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #936 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #936 (line in Coconut source)
        if not _coconut_match_check_7:  #938 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #938 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #938 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1]  #938 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, EventContent if TYPE_CHECKING or _coconut_type(EventContent) is _coconut_type else _coconut_checkable(EventContent)):  #938 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_79, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #938 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #938 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_80[0]  #938 (line in Coconut source)
                        if not _coconut_match_kwargs:  #938 (line in Coconut source)
                            _coconut_match_check_7 = True  #938 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_80 is None:  #938 (line in Coconut source)
                        _coconut_match_check_7 = None  #938 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_79, EventContent, 'EventContent', 1, ())  #938 (line in Coconut source)
            if _coconut_match_check_7:  #938 (line in Coconut source)
                state = _coconut_match_set_name_state  #938 (line in Coconut source)
                content = _coconut_match_set_name_content  #938 (line in Coconut source)
                if state.beginning is None:  #938 (line in Coconut source)

                    return (state._replace(contents=(*state.contents, content)), [])  #939 (line in Coconut source)
                else:  #938 (line in Coconut source)
                    _coconut_match_check_7 = False  #938 (line in Coconut source)

        if not _coconut_match_check_7:  #941 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #941 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #941 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[1]  #941 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, EventCDATA if TYPE_CHECKING or _coconut_type(EventCDATA) is _coconut_type else _coconut_checkable(EventCDATA)):  #941 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #941 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #941 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_82[0]  #941 (line in Coconut source)
                        if not _coconut_match_kwargs:  #941 (line in Coconut source)
                            _coconut_match_check_7 = True  #941 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_82 is None:  #941 (line in Coconut source)
                        _coconut_match_check_7 = None  #941 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_81, EventCDATA, 'EventCDATA', 1, ())  #941 (line in Coconut source)
            if _coconut_match_check_7:  #941 (line in Coconut source)
                state = _coconut_match_set_name_state  #941 (line in Coconut source)
                text = _coconut_match_set_name_text  #941 (line in Coconut source)
                if state.beginning is None:  #941 (line in Coconut source)

                    return (state._replace(contents=(*state.contents, ContentText(text))), [])  #942 (line in Coconut source)
                else:  #941 (line in Coconut source)
                    _coconut_match_check_7 = False  #941 (line in Coconut source)

        if not _coconut_match_check_7:  #943 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #943 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #943 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #943 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #943 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_83  #943 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_84  #943 (line in Coconut source)
                if not _coconut_match_kwargs:  #943 (line in Coconut source)
                    _coconut_match_check_7 = True  #943 (line in Coconut source)
            if _coconut_match_check_7:  #943 (line in Coconut source)
                state = _coconut_match_set_name_state  #943 (line in Coconut source)
                event = _coconut_match_set_name_event  #943 (line in Coconut source)
                if state.contents:  #943 (line in Coconut source)

                    _coconut_where_tidied_0 = [tidy for content in state.contents for tidy in _tidied(content)]  #946 (line in Coconut source)
                    _coconut_where_new_state_0, _coconut_where_events_0 = _prettify_next(state.level, event)  #947 (line in Coconut source)
                    return (_coconut_where_new_state_0, [*(_indented(state.level, _coconut_where_tidied_0) if _coconut_where_tidied_0 else []), *_coconut_where_events_0])  #944 (line in Coconut source)

                else:  #943 (line in Coconut source)
                    _coconut_match_check_7 = False  #943 (line in Coconut source)

        if not _coconut_match_check_7:  #948 (line in Coconut source)
            if not TYPE_CHECKING:  #948 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], _Layout)) if 1 <= _coconut_match_args_len <= 2 else False  #948 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #948 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #948 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #948 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[0]  #948 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #948 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_85, _Layout)):  #948 (line in Coconut source)
                        _coconut_match_temp_87 = _coconut_match_temp_85 if _coconut_type(_coconut_match_temp_85) is _Layout and _coconut.len(_coconut_match_temp_85) == 3 else _coconut_match_data_fields(_coconut_match_temp_85, _Layout, '_Layout', 3)  #948 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_86  #948 (line in Coconut source)
                        if (_coconut_match_temp_87 is not None) and (_coconut_match_temp_87[1] is None):  #948 (line in Coconut source)
                            _coconut_match_set_name_level = _coconut_match_temp_87[0]  #948 (line in Coconut source)
                            if not _coconut_match_kwargs:  #948 (line in Coconut source)
                                _coconut_match_check_7 = True  #948 (line in Coconut source)
                if _coconut_match_check_7:  #948 (line in Coconut source)
                    level = _coconut_match_set_name_level  #948 (line in Coconut source)
                    event = _coconut_match_set_name_event  #948 (line in Coconut source)

                    return _coconut_tail_call_of(_prettify_next)(level, event)  #948 (line in Coconut source)

        if not _coconut_match_check_7:  #949 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #949 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #949 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #949 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[0]  #949 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #949 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_88, _Layout))) and (_coconut.isinstance(_coconut_match_temp_89, EventEndElement if TYPE_CHECKING or _coconut_type(EventEndElement) is _coconut_type else _coconut_checkable(EventEndElement))):  #949 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is _Layout and _coconut.len(_coconut_match_temp_88) == 3 else _coconut_match_data_fields(_coconut_match_temp_88, _Layout, '_Layout', 3)  #949 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_89  #949 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_89, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #949 (line in Coconut source)
                        if (_coconut_match_temp_90 is not None) and (_coconut_match_temp_91 is not None):  #949 (line in Coconut source)
                            _coconut_match_set_name_level = _coconut_match_temp_90[0]  #949 (line in Coconut source)
                            _coconut_match_set_name_beginning = _coconut_match_temp_90[1]  #949 (line in Coconut source)
                            if not _coconut_match_kwargs:  #949 (line in Coconut source)
                                _coconut_match_check_7 = True  #949 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_91 is None:  #949 (line in Coconut source)
                            _coconut_match_check_7 = None  #949 (line in Coconut source)
                            _coconut_match_left_out_6 = (_coconut_match_temp_89, EventEndElement, 'EventEndElement', 1, ())  #949 (line in Coconut source)
                if _coconut_match_check_7:  #949 (line in Coconut source)
                    level = _coconut_match_set_name_level  #949 (line in Coconut source)
                    beginning = _coconut_match_set_name_beginning  #949 (line in Coconut source)
                    event = _coconut_match_set_name_event  #949 (line in Coconut source)

                    return (_Layout(level), _indented(level, [beginning, event]))  #950 (line in Coconut source)

        if not _coconut_match_check_7:  #951 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #951 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #951 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #951 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0]  #951 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #951 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_92, _Layout)):  #951 (line in Coconut source)
                        _coconut_match_temp_94 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is _Layout and _coconut.len(_coconut_match_temp_92) == 3 else _coconut_match_data_fields(_coconut_match_temp_92, _Layout, '_Layout', 3)  #951 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_93  #951 (line in Coconut source)
                        if _coconut_match_temp_94 is not None:  #951 (line in Coconut source)
                            _coconut_match_set_name_level = _coconut_match_temp_94[0]  #951 (line in Coconut source)
                            _coconut_match_set_name_beginning = _coconut_match_temp_94[1]  #951 (line in Coconut source)
                            if not _coconut_match_kwargs:  #951 (line in Coconut source)
                                _coconut_match_check_7 = True  #951 (line in Coconut source)
                if _coconut_match_check_7:  #951 (line in Coconut source)
                    level = _coconut_match_set_name_level  #951 (line in Coconut source)
                    beginning = _coconut_match_set_name_beginning  #951 (line in Coconut source)
                    event = _coconut_match_set_name_event  #951 (line in Coconut source)

                    _coconut_where_new_state_1, _coconut_where_events_1 = _prettify(_Layout(level + 1), event)  #954 (line in Coconut source)


                    return (_coconut_where_new_state_1, [*_indented(level, [beginning,]), *_coconut_where_events_1])  #952 (line in Coconut source)


        if not _coconut_match_check_7:  #936 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prettify', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_6)  #936 (line in Coconut source)




if TYPE_CHECKING:  #957 (line in Coconut source)
    def _prettify_next(level: int, event: _coconut.typing.Optional[Event]) -> (_coconut.typing.Tuple[_Layout, T.List[Event]]):  #957 (line in Coconut source)

        _coconut_case_fields_19 = _coconut_match_fields(None, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #959 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #960 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #964 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #967 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #970 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, EventEndDoctype, 'EventEndDoctype', 0)  # type: _coconut_matched_fields  #970 (line in Coconut source)
        if _coconut.isinstance(event, EventBeginElement):  #959 (line in Coconut source)
            _coconut_case_event_4 = event  #959 (line in Coconut source)
            return (_Layout(level, _coconut_case_event_4), [])  #959 (line in Coconut source)
        if _coconut.isinstance(event, EventEndElement):  #960 (line in Coconut source)
            _coconut_case_event_5 = event  #961 (line in Coconut source)
            _coconut_where_outer_0 = max(0, level - 1)  #963 (line in Coconut source)
            return (_Layout(_coconut_where_outer_0), _indented(_coconut_where_outer_0, [_coconut_case_event_5,]))  #961 (line in Coconut source)

        if _coconut.isinstance(event, EventInstruction):  #964 (line in Coconut source)
            _coconut_case_event_6 = event  #965 (line in Coconut source)
            return (_Layout(level), _indented(level, [_coconut_case_event_6,]))  #965 (line in Coconut source)
        if _coconut.isinstance(event, EventComment):  #967 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(EventComment)(event))[0]  #967 (line in Coconut source)
            return (_Layout(level), _indented(level, [EventComment(f" {_words(text)} "),]))  #968 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(EventBeginDocument, _coconut.typing.cast(EventBeginDocument, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #970 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(EventEndDoctype, _coconut.typing.cast(EventEndDoctype, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #970 (line in Coconut source)
        if (_coconut.is_instance(event, _coconut_case_instance_1) or  #972 (line in Coconut source)
            _coconut.is_instance(event, _coconut_case_instance_2)):  #973 (line in Coconut source)
            _coconut_case_event_7 = event  #973 (line in Coconut source)
            return (_Layout(level), [_coconut_case_event_7, _newline])  #973 (line in Coconut source)
        if event is None:  #974 (line in Coconut source)
            return (_Layout(level), [])  #974 (line in Coconut source)
        return (_Layout(level), [event,])  #975 (line in Coconut source)


else:  #957 (line in Coconut source)
    @_coconut_match_params('0 level, event', {"level": 'int', "event": '_coconut.typing.Optional[Event]', "return": '(_coconut.typing.Tuple[_Layout, T.List[Event]])'})  #957 (line in Coconut source)
    def _prettify_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #957 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #957 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #957 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #957 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #957 (line in Coconut source)
        if not _coconut_match_check_8:  #959 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #959 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #959 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #959 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #959 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, EventBeginElement if TYPE_CHECKING or _coconut_type(EventBeginElement) is _coconut_type else _coconut_checkable(EventBeginElement)):  #959 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_95  #959 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_96  #959 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_fields(_coconut_match_temp_96, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #959 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #959 (line in Coconut source)
                        if not _coconut_match_kwargs:  #959 (line in Coconut source)
                            _coconut_match_check_8 = True  #959 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_97 is None:  #959 (line in Coconut source)
                        _coconut_match_check_8 = None  #959 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_96, EventBeginElement, 'EventBeginElement', 2, ())  #959 (line in Coconut source)
            if _coconut_match_check_8:  #959 (line in Coconut source)
                level = _coconut_match_set_name_level  #959 (line in Coconut source)
                event = _coconut_match_set_name_event  #959 (line in Coconut source)

                return (_Layout(level, event), [])  #959 (line in Coconut source)

        if not _coconut_match_check_8:  #960 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #960 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #960 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #960 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #960 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, EventEndElement if TYPE_CHECKING or _coconut_type(EventEndElement) is _coconut_type else _coconut_checkable(EventEndElement)):  #960 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_98  #960 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_99  #960 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_99, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #960 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #960 (line in Coconut source)
                        if not _coconut_match_kwargs:  #960 (line in Coconut source)
                            _coconut_match_check_8 = True  #960 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_100 is None:  #960 (line in Coconut source)
                        _coconut_match_check_8 = None  #960 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_99, EventEndElement, 'EventEndElement', 1, ())  #960 (line in Coconut source)
            if _coconut_match_check_8:  #960 (line in Coconut source)
                level = _coconut_match_set_name_level  #960 (line in Coconut source)
                event = _coconut_match_set_name_event  #960 (line in Coconut source)

                _coconut_where_outer_0 = max(0, level - 1)  #963 (line in Coconut source)
                return (_Layout(_coconut_where_outer_0), _indented(_coconut_where_outer_0, [event,]))  #961 (line in Coconut source)


        if not _coconut_match_check_8:  #964 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #964 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #964 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #964 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #964 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, EventInstruction if TYPE_CHECKING or _coconut_type(EventInstruction) is _coconut_type else _coconut_checkable(EventInstruction)):  #964 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_temp_101  #964 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_102  #964 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_fields(_coconut_match_temp_102, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #964 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #964 (line in Coconut source)
                        if not _coconut_match_kwargs:  #964 (line in Coconut source)
                            _coconut_match_check_8 = True  #964 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_103 is None:  #964 (line in Coconut source)
                        _coconut_match_check_8 = None  #964 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_102, EventInstruction, 'EventInstruction', 1, ())  #964 (line in Coconut source)
            if _coconut_match_check_8:  #964 (line in Coconut source)
                level = _coconut_match_set_name_level  #964 (line in Coconut source)
                event = _coconut_match_set_name_event  #964 (line in Coconut source)

                return (_Layout(level), _indented(level, [event,]))  #965 (line in Coconut source)

        if not _coconut_match_check_8:  #967 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #967 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("level" not in _coconut_match_kwargs):  #967 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #967 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1]  #967 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, EventComment if TYPE_CHECKING or _coconut_type(EventComment) is _coconut_type else _coconut_checkable(EventComment)):  #967 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_fields(_coconut_match_temp_104, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #967 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #967 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_105[0]  #967 (line in Coconut source)
                        if not _coconut_match_kwargs:  #967 (line in Coconut source)
                            _coconut_match_check_8 = True  #967 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_105 is None:  #967 (line in Coconut source)
                        _coconut_match_check_8 = None  #967 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_104, EventComment, 'EventComment', 1, ())  #967 (line in Coconut source)
            if _coconut_match_check_8:  #967 (line in Coconut source)
                level = _coconut_match_set_name_level  #967 (line in Coconut source)
                text = _coconut_match_set_name_text  #967 (line in Coconut source)

                return (_Layout(level), _indented(level, [EventComment(f" {_words(text)} "),]))  #968 (line in Coconut source)

        if not _coconut_match_check_8:  #970 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #970 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #970 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #970 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #970 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_106  #970 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_107  #970 (line in Coconut source)
                if not _coconut_match_kwargs:  #970 (line in Coconut source)
                    _coconut_match_check_8 = True  #970 (line in Coconut source)
            if _coconut_match_check_8:  #970 (line in Coconut source)
                _coconut_match_check_8 = False  #970 (line in Coconut source)
                if not _coconut_match_check_8:  #970 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_107, EventBeginDocument if TYPE_CHECKING or _coconut_type(EventBeginDocument) is _coconut_type else _coconut_checkable(EventBeginDocument)):  #970 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_match_fields(_coconut_match_temp_107, EventBeginDocument, 'EventBeginDocument', 0)  # type: _coconut_matched_fields  #970 (line in Coconut source)
                        if _coconut_match_temp_108 is not None:  #970 (line in Coconut source)
                            _coconut_match_check_8 = True  #970 (line in Coconut source)

                if not _coconut_match_check_8:  #970 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_temp_107  #970 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_109, EventEndDoctype if TYPE_CHECKING or _coconut_type(EventEndDoctype) is _coconut_type else _coconut_checkable(EventEndDoctype)):  #970 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_match_fields(_coconut_match_temp_109, EventEndDoctype, 'EventEndDoctype', 0)  # type: _coconut_matched_fields  #970 (line in Coconut source)
                        if _coconut_match_temp_110 is not None:  #970 (line in Coconut source)
                            _coconut_match_check_8 = True  #970 (line in Coconut source)

            if _coconut_match_check_8:  #970 (line in Coconut source)
                level = _coconut_match_set_name_level  #970 (line in Coconut source)
                event = _coconut_match_set_name_event  #970 (line in Coconut source)

                return (_Layout(level), [event, _newline])  #973 (line in Coconut source)

        if not _coconut_match_check_8:  #974 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #974 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("level" not in _coconut_match_kwargs):  #974 (line in Coconut source)
                if _coconut_match_args[1] is None:  #974 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[0]  #974 (line in Coconut source)
                    if not _coconut_match_kwargs:  #974 (line in Coconut source)
                        _coconut_match_check_8 = True  #974 (line in Coconut source)
            if _coconut_match_check_8:  #974 (line in Coconut source)
                level = _coconut_match_set_name_level  #974 (line in Coconut source)

                return (_Layout(level), [])  #974 (line in Coconut source)

        if not _coconut_match_check_8:  #975 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #975 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #975 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #975 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #975 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_111  #975 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_112  #975 (line in Coconut source)
                if not _coconut_match_kwargs:  #975 (line in Coconut source)
                    _coconut_match_check_8 = True  #975 (line in Coconut source)
            if _coconut_match_check_8:  #975 (line in Coconut source)
                level = _coconut_match_set_name_level  #975 (line in Coconut source)
                event = _coconut_match_set_name_event  #975 (line in Coconut source)

                return (_Layout(level), [event,])  #975 (line in Coconut source)



        if not _coconut_match_check_8:  #957 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prettify_next', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_7)  #957 (line in Coconut source)




if TYPE_CHECKING:  #978 (line in Coconut source)
    _Rendering = _coconut.TypeAliasType("_Rendering", '(_coconut.typing.Tuple[_Layout, _Writing])')  # type: _coconut.typing.TypeAlias  #978 (line in Coconut source)
else:  #978 (line in Coconut source)
    _Rendering = _coconut_type_alias('_Rendering', '(_coconut.typing.Tuple[_Layout, _Writing])', _coconut.globals())  #978 (line in Coconut source)



_no_rendering: _Rendering = (_no_layout, _no_writing)  #981 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #981 (line in Coconut source)


def _render(  #984 (line in Coconut source)
    settings: RenderSettings,  #985 (line in Coconut source)
    state: _Rendering,  #986 (line in Coconut source)
    event: _coconut.typing.Optional[Event]) -> (  #987 (line in Coconut source)
    _coconut.typing.Tuple[_Rendering, T.List[str]]):  #988 (line in Coconut source)
    """The text of an event, which can come later."""  #989 (line in Coconut source)
    layout, writing = state  #990 (line in Coconut source)
    # (without a declaration, there's nothing at the beginning to put a newline after)
    pretty = settings.rsPretty and (  #992 (line in Coconut source)
        settings.rsXMLDeclaration or not (isinstance)(event, EventBeginDocument))  #993 (line in Coconut source)
    new_layout, events = (  #995 (line in Coconut source)
        _prettify(layout, event)  #996 (line in Coconut source)
        if pretty  #997 (line in Coconut source)
        else (layout, [] if event is None else [event,]))  #998 (line in Coconut source)
    pieces: T.List[_coconut.typing.Optional[Event]] = [*events, *([None,] if event is None else [])]  #1000 (line in Coconut source)
    steps = list(  #1001 (line in Coconut source)
        scan(lambda at, piece: _render_event(settings, at[0], piece), pieces, (writing, [])))  #1002 (line in Coconut source)
    return ((new_layout, steps[-1][0]), [text for _, texts in steps for text in texts])  #1004 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #984 (line in Coconut source)


def _render_events(settings: RenderSettings, events: _coconut.typing.Iterable[Event]) -> str:  #1007 (line in Coconut source)
    """A whole document."""  #1008 (line in Coconut source)
    return "".join(_transduce(_partial(_render, settings), _no_rendering, events))  #1009 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_events)  #1007 (line in Coconut source)


__all__ = [  #1012 (line in Coconut source)
    "ParseSettings", "RenderSettings", "DecodeEntities", "DecodeIllegalCharacters"]  #1013 (line in Coconut source)
