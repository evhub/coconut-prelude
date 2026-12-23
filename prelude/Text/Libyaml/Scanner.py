#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc32f75a

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Text/Libyaml/Scanner.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
Text.Libyaml.Scanner: splitting a YAML document into tokens.

It follows libyaml's scanner, whose tokens include ones for the start and end
of each block, from the indentation. What makes YAML hard to scan is that a
mapping's key looks like any other node until the : after it, so the tokens
for the key and its mapping are put in the queue afterwards, before the tokens
that are already there. That's why next_token goes on scanning for as long as
the next token could still turn out to be a key, which is until the end of its
line at the latest.

A Scanner never changes: each function here gives a new one, further along.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import re as _re  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)
from bisect import bisect_right as _bisect_right  #17 (line in Coconut source)

from prelude.Text.Libyaml.Types import DoubleQuoted  #19 (line in Coconut source)
from prelude.Text.Libyaml.Types import Folded  #19 (line in Coconut source)
from prelude.Text.Libyaml.Types import Literal  #19 (line in Coconut source)
from prelude.Text.Libyaml.Types import Plain  #19 (line in Coconut source)
from prelude.Text.Libyaml.Types import SingleQuoted  #19 (line in Coconut source)
from prelude.Text.Libyaml.Types import Style  #19 (line in Coconut source)
from prelude.Text.Libyaml.Types import YamlMark  #19 (line in Coconut source)
from prelude.Text.Libyaml.Types import YamlParseException  #19 (line in Coconut source)


class _coconut_union_Kind(_coconut.union_base):  #31 (line in Coconut source)
    """What a token is."""  #32 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[StreamStart], _coconut.typing.Type[StreamEnd], _coconut.typing.Type[VersionDirective], _coconut.typing.Type[TagDirective], _coconut.typing.Type[DocumentStart], _coconut.typing.Type[DocumentEnd], _coconut.typing.Type[BlockSequenceStart], _coconut.typing.Type[BlockMappingStart], _coconut.typing.Type[BlockEnd], _coconut.typing.Type[FlowSequenceStart], _coconut.typing.Type[FlowSequenceEnd], _coconut.typing.Type[FlowMappingStart], _coconut.typing.Type[FlowMappingEnd], _coconut.typing.Type[BlockEntry], _coconut.typing.Type[FlowEntry], _coconut.typing.Type[Key], _coconut.typing.Type[Value], _coconut.typing.Type[Alias], _coconut.typing.Type[AnchorName], _coconut.typing.Type[TagName], _coconut.typing.Type[Scalar]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Kind]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('StreamStart', 'StreamEnd', 'VersionDirective', 'TagDirective', 'DocumentStart', 'DocumentEnd', 'BlockSequenceStart', 'BlockMappingStart', 'BlockEnd', 'FlowSequenceStart', 'FlowSequenceEnd', 'FlowMappingStart', 'FlowMappingEnd', 'BlockEntry', 'FlowEntry', 'Key', 'Value', 'Alias', 'AnchorName', 'TagName', 'Scalar')  #31 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Kind'))(_coconut_union_Kind)  #31 (line in Coconut source)
class StreamStart(_coconut_union_Kind, _coconut.collections.namedtuple("StreamStart", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class StreamEnd(_coconut_union_Kind, _coconut.collections.namedtuple("StreamEnd", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class VersionDirective(_coconut_union_Kind, _coconut.typing.NamedTuple("VersionDirective", [("major", 'int'), ("minor", 'int')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('major', 'minor')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        major: int  #35 (line in Coconut source)
        minor: int  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (major, minor,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('major', 'minor'))  #35 (line in Coconut source)
class TagDirective(_coconut_union_Kind, _coconut.typing.NamedTuple("TagDirective", [("handle", 'str'), ("prefix", 'str')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('handle', 'prefix')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        handle: str  #36 (line in Coconut source)
        prefix: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle, prefix,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handle', 'prefix'))  #36 (line in Coconut source)
class DocumentStart(_coconut_union_Kind, _coconut.collections.namedtuple("DocumentStart", ()), _coconut.union_variant):  #37 (line in Coconut source)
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

class DocumentEnd(_coconut_union_Kind, _coconut.collections.namedtuple("DocumentEnd", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class BlockSequenceStart(_coconut_union_Kind, _coconut.collections.namedtuple("BlockSequenceStart", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class BlockMappingStart(_coconut_union_Kind, _coconut.collections.namedtuple("BlockMappingStart", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class BlockEnd(_coconut_union_Kind, _coconut.collections.namedtuple("BlockEnd", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class FlowSequenceStart(_coconut_union_Kind, _coconut.collections.namedtuple("FlowSequenceStart", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class FlowSequenceEnd(_coconut_union_Kind, _coconut.collections.namedtuple("FlowSequenceEnd", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class FlowMappingStart(_coconut_union_Kind, _coconut.collections.namedtuple("FlowMappingStart", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class FlowMappingEnd(_coconut_union_Kind, _coconut.collections.namedtuple("FlowMappingEnd", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class BlockEntry(_coconut_union_Kind, _coconut.collections.namedtuple("BlockEntry", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class FlowEntry(_coconut_union_Kind, _coconut.collections.namedtuple("FlowEntry", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class Key(_coconut_union_Kind, _coconut.collections.namedtuple("Key", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class Value(_coconut_union_Kind, _coconut.collections.namedtuple("Value", ()), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

class Alias(_coconut_union_Kind, _coconut.typing.NamedTuple("Alias", [("name", 'str')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('name',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        name: str  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #50 (line in Coconut source)
class AnchorName(_coconut_union_Kind, _coconut.typing.NamedTuple("AnchorName", [("name", 'str')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('name',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        name: str  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #51 (line in Coconut source)
class TagName(_coconut_union_Kind, _coconut.typing.NamedTuple("TagName", [("handle", 'str'), ("suffix", 'str')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('handle', 'suffix')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        handle: str  #52 (line in Coconut source)
        suffix: str  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handle, suffix,) = _coconut.data_field_getters(2)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handle', 'suffix'))  #52 (line in Coconut source)
class Scalar(_coconut_union_Kind, _coconut.typing.NamedTuple("Scalar", [("text", 'str'), ("style", 'Style')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('text', 'style')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        text: str  #53 (line in Coconut source)
        style: Style  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, style,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'style'))  #53 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    Kind = StreamStart | StreamEnd | VersionDirective | TagDirective | DocumentStart | DocumentEnd | BlockSequenceStart | BlockMappingStart | BlockEnd | FlowSequenceStart | FlowSequenceEnd | FlowMappingStart | FlowMappingEnd | BlockEntry | FlowEntry | Key | Value | Alias | AnchorName | TagName | Scalar  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_Kind.__union_variants__ = (StreamStart, StreamEnd, VersionDirective, TagDirective, DocumentStart, DocumentEnd, BlockSequenceStart, BlockMappingStart, BlockEnd, FlowSequenceStart, FlowSequenceEnd, FlowMappingStart, FlowMappingEnd, BlockEntry, FlowEntry, Key, Value, Alias, AnchorName, TagName, Scalar)  #31 (line in Coconut source)
    _coconut_union_Kind.__union__ = _coconut_union_Kind  #31 (line in Coconut source)
    Kind = _coconut_union_Kind  #31 (line in Coconut source)

class Token(_coconut.typing.NamedTuple("Token", [("kind", 'Kind'), ("start", 'int'), ("end", 'int')])):  #56 (line in Coconut source)
    """A token, and where it starts and ends in the document."""  #57 (line in Coconut source)


    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('kind', 'start', 'end')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        kind: Kind  #56 (line in Coconut source)
        start: int  #56 (line in Coconut source)
        end: int  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, start, end,) = _coconut.data_field_getters(3)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'start', 'end'))  #56 (line in Coconut source)

class Source(_coconut.typing.NamedTuple("Source", [("text", 'str'), ("lines", 'T.List[int]')])):  #60 (line in Coconut source)
    """
    A document, whose line breaks are all line feeds (or the breaks U+2028 and
    U+2029, which YAML 1.1 has too), with some null characters after its end,
    and where each of its lines starts.
    """  #65 (line in Coconut source)

    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('text', 'lines')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        text: str  #60 (line in Coconut source)
        lines: T.List[int]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, lines,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    def line(self, at: int) -> int:  #67 (line in Coconut source)
        return _bisect_right(self.lines, at) - 1  #67 (line in Coconut source)


    def column(self, at: int) -> int:  #69 (line in Coconut source)
        return at - self.lines[self.line(at)]  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def mark(self, at: int) -> YamlMark:  #71 (line in Coconut source)
        line = self.line(at)  #72 (line in Coconut source)
        return _coconut_tail_call_of(YamlMark)(at, line, at - self.lines[line])  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def place(self, at: int) -> YamlMark:  #75 (line in Coconut source)
        """The mark of a token, where the end of the document counts as being on a new line."""  #76 (line in Coconut source)
        mark = self.mark(at)  #77 (line in Coconut source)
        if mark.yamlColumn and self.text[at] == "\0":  #80 (line in Coconut source)
            return _coconut_tail_call_of(mark._replace)(yamlLine=mark.yamlLine + 1, yamlColumn=0)  #79 (line in Coconut source)
        return mark  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'lines'))  #78 (line in Coconut source)

class _SimpleKey(_coconut.typing.NamedTuple("_SimpleKey", [("at", 'int'), ("number", 'int'), ("required", 'bool')])):  #85 (line in Coconut source)
    """
    Where a key may have started, which token of the document it would come
    before, and whether nothing else can be there.
    """  #89 (line in Coconut source)


    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('at', 'number', 'required')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        at: int  #85 (line in Coconut source)
        number: int  #85 (line in Coconut source)
        required: bool  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (at, number, required,) = _coconut.data_field_getters(3)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('at', 'number', 'required'))  #85 (line in Coconut source)

class Scanner(_coconut.typing.NamedTuple("Scanner", [("source", 'Source'), ("at", 'int'), ("allowed", 'bool'), ("indent", 'int'), ("indents", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, T.Any])]'), ("keys", 'T.Tuple[_coconut.typing.Optional[_SimpleKey], ...]'), ("queue", 'T.Tuple[Token, ...]'), ("taken", 'int')])):  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
    """How far the scanner has come."""  #102 (line in Coconut source)


    __slots__ = ()  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
    _coconut_is_data = True  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
    __match_args__ = ('source', 'at', 'allowed', 'indent', 'indents', 'keys', 'queue', 'taken')  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
    def __eq__(self, other):  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
    def __hash__(self):  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
    if not TYPE_CHECKING:  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        source: Source  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        at: int  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        allowed: bool  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        indent: int  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        indents: _coconut.typing.Optional[(_coconut.typing.Tuple[int, T.Any])]  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        keys: T.Tuple[_coconut.typing.Optional[_SimpleKey], ...]  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        queue: T.Tuple[Token, ...]  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        taken: int  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source, at, allowed, indent, indents, keys, queue, taken,) = _coconut.data_field_getters(8)  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source', 'at', 'allowed', 'indent', 'indents', 'keys', 'queue', 'taken'))  # how many tokens came before the queue  # one for this block and one for each flow collection that's open, the innermost last  # the indentation of the blocks around this one  # whether a key may start here  #92 (line in Coconut source)

_BREAK = r"[\n\u2028\u2029]"  #105 (line in Coconut source)
_BLANK = r"[ \t\n\u2028\u2029\0]"  #106 (line in Coconut source)
_BLANKS = frozenset(" \t\n\u2028\u2029\0")  #107 (line in Coconut source)
_BREAKS = frozenset("\n\u2028\u2029")  #108 (line in Coconut source)
_COMMENT = r"(?:#[^\n\u2028\u2029\0]*)?"  #109 (line in Coconut source)
_WORD = r"[-0-9A-Za-z_]"  #110 (line in Coconut source)
_URI = r"[-0-9A-Za-z_;/?:@&=+$.%!~*'()]"  #111 (line in Coconut source)

_break = _re.compile(_BREAK)  #113 (line in Coconut source)
_indicator = _re.compile(r"(?:---|\.\.\.)(?=" + _BLANK + ")")  #114 (line in Coconut source)

# What's between two tokens. Tabs aren't allowed where indentation could be.
_flow_space = _re.compile(fr"(?:[ \t]*{_COMMENT}{_BREAK}\ufeff?)*[ \t]*{_COMMENT}")  #117 (line in Coconut source)
_line_space = _re.compile(fr"(?: *{_COMMENT}{_BREAK}\ufeff?)* *{_COMMENT}")  #118 (line in Coconut source)
_end_of_line = _re.compile(fr"[ \t]*{_COMMENT}({_BREAK}\ufeff?)?")  #119 (line in Coconut source)

# The part of a plain scalar that's on one line.
_plain_block = _re.compile(  #122 (line in Coconut source)
    r"(?:[^ \t\n\u2028\u2029\0:#]+|:(?!BLANK)|(?<!BLANK)#|[ \t]+(?![ \t\n\u2028\u2029\0#]|:BLANK))*".replace(  #123 (line in Coconut source)
        "BLANK", _BLANK))  #124 (line in Coconut source)
_plain_flow = _re.compile(  #127 (line in Coconut source)
    r"(?:[^ \t\n\u2028\u2029\0:#,\[\]{}]+|:(?!BLANK|[,?\[\]{}])|(?<!BLANK)#|[ \t]+(?![ \t\n\u2028\u2029\0#,\[\]{}]|:BLANK))*".replace(  #128 (line in Coconut source)
        "BLANK", _BLANK))  #129 (line in Coconut source)
_folds = _re.compile(fr"[ \t]*({_BREAK}(?:[ \t]*{_BREAK})*)[ \t]*")  #132 (line in Coconut source)
_tab_first = _re.compile(fr"{_BREAK}( *)\t")  #133 (line in Coconut source)

_single = _re.compile(r"'([^'\0]*(?:''[^'\0]*)*)'(?!')")  #135 (line in Coconut source)
_double = _re.compile(r'"([^"\\\0]*(?:\\[^\0][^"\\\0]*)*)"')  #136 (line in Coconut source)
_document_inside = _re.compile(fr"(?<={_BREAK})(?:---|\.\.\.)(?={_BLANK})")  #137 (line in Coconut source)
_escapes = _re.compile(  #138 (line in Coconut source)
    fr"\\({_BREAK}(?:[ \t]*{_BREAK})*)[ \t]*|\\(?:x([0-9A-Fa-f]{{2}})|u([0-9A-Fa-f]{{4}})|U([0-9A-Fa-f]{{8}})|(.))|"  #139 (line in Coconut source)
    + _folds.pattern)  #140 (line in Coconut source)

_ESCAPED = frozendict({  #143 (line in Coconut source)
    "0": "\0",  #144 (line in Coconut source)
    "a": "\a",  #145 (line in Coconut source)
    "b": "\b",  #146 (line in Coconut source)
    "t": "\t",  #147 (line in Coconut source)
    "\t": "\t",  #148 (line in Coconut source)
    "n": "\n",  #149 (line in Coconut source)
    "v": "\v",  #150 (line in Coconut source)
    "f": "\f",  #151 (line in Coconut source)
    "r": "\r",  #152 (line in Coconut source)
    "e": "\x1b",  #153 (line in Coconut source)
    " ": " ",  #154 (line in Coconut source)
    '"': '"',  #155 (line in Coconut source)
    "/": "/",  #156 (line in Coconut source)
    "\\": "\\",  #157 (line in Coconut source)
    "N": "\x85",  #158 (line in Coconut source)
    "_": "\xa0",  #159 (line in Coconut source)
    "L": "\u2028",  #160 (line in Coconut source)
    "P": "\u2029"})  #161 (line in Coconut source)

_block_header = _re.compile(fr"[|>](?:([+-])([0-9])?|([0-9])([+-])?)?[ \t]*{_COMMENT}")  #164 (line in Coconut source)
_leading_lines = _re.compile(fr"(?: *{_BREAK})*( *)")  #165 (line in Coconut source)
_folded_break = _re.compile(  #166 (line in Coconut source)
    fr"(?:\A|(?<={_BREAK}))([^ \t\n\u2028\u2029][^\n\u2028\u2029]*)\n({_BREAK}*)(?=[^ \t\n\u2028\u2029])")  #167 (line in Coconut source)
_trailing_breaks = _re.compile(fr"{_BREAK}*\Z")  #169 (line in Coconut source)

_anchor = _re.compile(fr"[&*]({_WORD}*)([ \t\n\u2028\u2029\0?:,\]}}%@`])?")  #171 (line in Coconut source)
_verbatim_tag = _re.compile(r"!<((?:" + _URI + r"|[,\[\]])*)")  #172 (line in Coconut source)
_tag_handle = _re.compile(fr"!(?:{_WORD}*!)?")  #173 (line in Coconut source)
_uris = _re.compile(_URI + "*")  #174 (line in Coconut source)
_octets = _re.compile(r"(?:%[0-9A-Fa-f]{2})+")  #175 (line in Coconut source)

_directive = _re.compile(fr"%({_WORD}*)")  #177 (line in Coconut source)
_version = _re.compile(r"[ \t]*([0-9]{1,9})\.([0-9]{1,9})")  #178 (line in Coconut source)
_tag_prefix = _re.compile(fr"[ \t]*(!(?:{_WORD}*!)?)[ \t]+((?:{_URI}|[,\[\]])+)")  #179 (line in Coconut source)
_control = _re.compile(r"[^\t\n\r\x20-\x7e\x85\xa0-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]")  #180 (line in Coconut source)


def scanner(text: str) -> Scanner:  #183 (line in Coconut source)
    """The scanner for a document, before its first token."""  #184 (line in Coconut source)
    normal = _re.sub("\r\n?|\x85", "\n", text.removeprefix("\ufeff"))  #185 (line in Coconut source)
    source = Source(normal + "\0" * 4, [0, *(m.end() for m in _break.finditer(normal))])  #186 (line in Coconut source)
    bad = _control.search(normal)  #187 (line in Coconut source)
    if bad is not None:  #188 (line in Coconut source)
        raise YamlParseException("control characters are not allowed", "", source.mark(bad.start()))  #189 (line in Coconut source)
    return Scanner(source, 0, True, -1, None, (None,), (Token(StreamStart(), 0, 0),), 0)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanner)  #183 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def next_token(s: Scanner) -> Scanner:  #193 (line in Coconut source)
    """The scanner once the next token is the first in its queue for certain."""  #194 (line in Coconut source)
    while True:  #193 (line in Coconut source)
        _coconut_case_match_to_0 = s.queue  #194 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #196 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #196 (line in Coconut source)
            _coconut_case_match_check_0 = True  #196 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #196 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ():\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #196 (line in Coconut source)
            try:  #197 (line in Coconut source)
                _coconut_tre_check_0 = next_token is _coconut_recursive_func_0  #197 (line in Coconut source)
            except _coconut.NameError:  #197 (line in Coconut source)
                _coconut_tre_check_0 = False  #197 (line in Coconut source)
            if _coconut_tre_check_0:  #197 (line in Coconut source)
                (s,) = (_fetch(s),)  #197 (line in Coconut source)
                continue  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                return _coconut_tail_call_of(next_token)(_fetch(s))  #197 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #198 (line in Coconut source)
            current = _forget_stale(s)  #199 (line in Coconut source)
            if any((key is not None and key.number == s.taken for key in current.keys)):  #200 (line in Coconut source)
                try:  #201 (line in Coconut source)
                    _coconut_tre_check_0 = next_token is _coconut_recursive_func_0  #201 (line in Coconut source)
                except _coconut.NameError:  #201 (line in Coconut source)
                    _coconut_tre_check_0 = False  #201 (line in Coconut source)
                if _coconut_tre_check_0:  #201 (line in Coconut source)
                    (s,) = (_fetch(current),)  #201 (line in Coconut source)
                    continue  #201 (line in Coconut source)
                else:  #201 (line in Coconut source)
                    return _coconut_tail_call_of(next_token)(_fetch(current))  #201 (line in Coconut source)

            return current  #202 (line in Coconut source)
        return None  #193 (line in Coconut source)

_coconut_recursive_func_0 = next_token  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_token)  #193 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def drop_token(s: Scanner) -> Scanner:  #205 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(queue=s.queue[1:], taken=s.taken + 1)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop_token)  #205 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _failure(source: Source, context: str, problem: str, at: int) -> YamlParseException:  #208 (line in Coconut source)
    return _coconut_tail_call_of(YamlParseException)(problem, context, source.mark(at))  #209 (line in Coconut source)


# Every function from here to the scalars goes from one scanner to the next.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _fetch(s: Scanner) -> Scanner:  #215 (line in Coconut source)
    """Puts at least one more token in the queue."""  #216 (line in Coconut source)
    at, allowed = _next_place(s)  #217 (line in Coconut source)
    here = _unroll(_forget_stale(s._replace(at=at, allowed=allowed)), s.source.column(at))  #218 (line in Coconut source)
    return _coconut_tail_call_of(_STARTS.get(s.source.text[at], _plain))(here)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fetch)  #215 (line in Coconut source)


def _next_place(s: Scanner) -> (_coconut.typing.Tuple[int, bool]):  #222 (line in Coconut source)
    """Where the next token starts, and whether it can be a key."""  #223 (line in Coconut source)
    text = s.source.text  #224 (line in Coconut source)
    if len(s.keys) > 1:  #225 (line in Coconut source)
        return _end(_flow_space, text, s.at), s.allowed  #226 (line in Coconut source)
    if s.allowed:  #227 (line in Coconut source)
        return _end(_line_space, text, s.at), True  #228 (line in Coconut source)
    m = _found(_end_of_line, text, s.at)  #229 (line in Coconut source)
    if m.group(1) is None:  #230 (line in Coconut source)
        return m.end(), False  #231 (line in Coconut source)
    return _end(_line_space, text, m.end()), True  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_place)  #222 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _found(pattern: _re.Pattern[str], text: str, at: int) -> _re.Match[str]:  #235 (line in Coconut source)
    """The match of a pattern that always matches."""  #236 (line in Coconut source)
    return _coconut_tail_call_of(T.cast)(_re.Match[str], pattern.match(text, at))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #235 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def _end(pattern: _re.Pattern[str], text: str, at: int) -> int:  #240 (line in Coconut source)
    return _coconut_tail_call_of(_found(pattern, text, at).end)()  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #240 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def _forget_stale(s: Scanner) -> Scanner:  #243 (line in Coconut source)
    """Without the keys that would have to have ended by now."""  #244 (line in Coconut source)
    if not any(s.keys):  #245 (line in Coconut source)
        return s  #246 (line in Coconut source)
    line = s.source.lines[s.source.line(s.at)]  #247 (line in Coconut source)
    stale = [key is not None and (key.at < line or key.at + 1024 < s.at) for key in s.keys]  #248 (line in Coconut source)
    if not any(stale):  #249 (line in Coconut source)
        return s  #250 (line in Coconut source)
    consume((_check_forgotten(s, key) for key, old in zip(s.keys, stale) if old))  #251 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(keys=tuple((None if old else key for key, old in zip(s.keys, stale))))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forget_stale)  #243 (line in Coconut source)


def _check_forgotten(s: Scanner, key: _coconut.typing.Optional[_SimpleKey]) -> None:  #255 (line in Coconut source)
    if key is not None and key.required:  #256 (line in Coconut source)
        raise YamlParseException("could not find expected ':'", "while scanning a simple key", s.source.place(s.at))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_forgotten)  #255 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _without_key(s: Scanner) -> Scanner:  #260 (line in Coconut source)
    """What's here ends whatever could have been a key."""  #261 (line in Coconut source)
    _coconut_case_match_to_1 = s.keys[-1]  #262 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #263 (line in Coconut source)
    if TYPE_CHECKING:  #263 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #263 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #263 (line in Coconut source)
        _coconut_case_match_check_1 = True  #263 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #263 (line in Coconut source)
        return s  #264 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #265 (line in Coconut source)
        if TYPE_CHECKING:  #265 (line in Coconut source)
            key = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #265 (line in Coconut source)
            try: assert s.keys[-1] is not None and _coconut_case_match_to_1 is not None  #265 (line in Coconut source)
            finally: pass  #265 (line in Coconut source)
        key = _coconut_case_match_to_1  #265 (line in Coconut source)
        _check_forgotten(s, key)  #266 (line in Coconut source)
        return _coconut_tail_call_of(s._replace)(keys=(*s.keys[:-1], None))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_key)  #260 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def _with_key(s: Scanner) -> Scanner:  #270 (line in Coconut source)
    """A key could start here."""  #271 (line in Coconut source)
    if not s.allowed:  #272 (line in Coconut source)
        return s  #273 (line in Coconut source)
    required = len(s.keys) == 1 and s.indent == s.source.column(s.at)  #274 (line in Coconut source)
    before = _without_key(s)  #275 (line in Coconut source)
    return _coconut_tail_call_of(before._replace)(keys=(*before.keys[:-1], _SimpleKey(s.at, s.taken + len(s.queue), required)))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_key)  #270 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def _add(s: Scanner, kind: Kind, end: int, allowed: bool) -> Scanner:  #279 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(at=end, allowed=allowed, queue=(*s.queue, Token(kind, s.at, end)))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #279 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _insert(s: Scanner, kind: Kind, number: int, at: int) -> Scanner:  #283 (line in Coconut source)
    """Puts in a token before one that's already in the queue, or at its end."""  #284 (line in Coconut source)
    place = number - s.taken  #285 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(queue=(*s.queue[:place], Token(kind, at, at), *s.queue[place:]))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert)  #283 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def _roll(s: Scanner, kind: Kind, number: int, at: int) -> Scanner:  #289 (line in Coconut source)
    """Starts a block at this token, if it's further in than the one around it."""  #290 (line in Coconut source)
    column = s.source.column(at)  #291 (line in Coconut source)
    if len(s.keys) > 1 or s.indent >= column:  #292 (line in Coconut source)
        return s  #293 (line in Coconut source)
    return _coconut_tail_call_of(_insert(s, kind, number, at)._replace)(indent=column, indents=(s.indent, s.indents))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_roll)  #289 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def _unroll(s: Scanner, column: int) -> Scanner:  #297 (line in Coconut source)
    """Ends the blocks that are further in than this."""  #298 (line in Coconut source)
    while True:  #297 (line in Coconut source)
        if len(s.keys) > 1:  #299 (line in Coconut source)
            return s  #300 (line in Coconut source)
        _coconut_case_match_to_2 = s.indents  #301 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #302 (line in Coconut source)
        if TYPE_CHECKING:  #302 (line in Coconut source)
            _coconut_match_set_name_outer = _coconut_sentinel  #302 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #302 (line in Coconut source)
            outer = _coconut_sentinel  #302 (line in Coconut source)
            rest = _coconut_sentinel  #302 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #302 (line in Coconut source)
            _coconut_match_set_name_outer = _coconut_case_match_to_2[0]  #302 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #302 (line in Coconut source)
            _coconut_case_match_check_2 = True  #302 (line in Coconut source)
        if _coconut_case_match_check_2:  #302 (line in Coconut source)
            outer = _coconut_match_set_name_outer  #302 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #302 (line in Coconut source)
        if _coconut_case_match_check_2 and not (s.indent > column):  #302 (line in Coconut source)
            _coconut_case_match_check_2 = False  #302 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #302 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (outer, rest) if s.indent > column:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                assert s.indent > column  #302 (line in Coconut source)
            try:  #303 (line in Coconut source)
                _coconut_tre_check_0 = _unroll is _coconut_recursive_func_1  #303 (line in Coconut source)
            except _coconut.NameError:  #303 (line in Coconut source)
                _coconut_tre_check_0 = False  #303 (line in Coconut source)
            if _coconut_tre_check_0:  #303 (line in Coconut source)
                (s, column,) = (  #303 (line in Coconut source)
                    s._replace(indent=outer, indents=rest, queue=(*s.queue, Token(BlockEnd(), s.at, s.at))),  #304 (line in Coconut source)
                    column,)  #305 (line in Coconut source)
                continue  #303 (line in Coconut source)
            else:  #303 (line in Coconut source)
                return _coconut_tail_call_of(_unroll)(  #303 (line in Coconut source)
                    s._replace(indent=outer, indents=rest, queue=(*s.queue, Token(BlockEnd(), s.at, s.at))),  #304 (line in Coconut source)
                    column)  #305 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #307 (line in Coconut source)
            return s  #308 (line in Coconut source)
        return None  #297 (line in Coconut source)

_coconut_recursive_func_1 = _unroll  #297 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #297 (line in Coconut source)


def _is_blank(s: Scanner, at: int) -> bool:  #311 (line in Coconut source)
    return s.source.text[at] in _BLANKS  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_blank)  #311 (line in Coconut source)


def _is_document(s: Scanner) -> bool:  #314 (line in Coconut source)
    return _indicator.match(s.source.text, s.at) is not None and s.source.column(s.at) == 0  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_document)  #314 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def _stream_end(s: Scanner) -> Scanner:  #318 (line in Coconut source)
    here = _unroll(s, -1)  #319 (line in Coconut source)
    consume((_check_forgotten(here, key) for key in here.keys))  #320 (line in Coconut source)
    return _coconut_tail_call_of(_add)(here._replace(keys=tuple((None for _ in here.keys))), StreamEnd(), s.at, False)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_end)  #318 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _document(s: Scanner, kind: Kind) -> Scanner:  #324 (line in Coconut source)
    return _coconut_tail_call_of(_add)(_without_key(_unroll(s, -1)), kind, s.at + 3, False)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document)  #324 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _open_flow(kind: Kind, s: Scanner) -> Scanner:  #327 (line in Coconut source)
    inside = _add(_with_key(s), kind, s.at + 1, True)  #328 (line in Coconut source)
    return _coconut_tail_call_of(inside._replace)(keys=(*inside.keys, None))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_flow)  #327 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def _close_flow(kind: Kind, s: Scanner) -> Scanner:  #332 (line in Coconut source)
    inside = _add(_without_key(s), kind, s.at + 1, False)  #333 (line in Coconut source)
    if len(inside.keys) > 1:  #334 (line in Coconut source)
        return _coconut_tail_call_of(inside._replace)(keys=inside.keys[:-1])  #334 (line in Coconut source)
    return inside  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close_flow)  #332 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _flow_entry(s: Scanner) -> Scanner:  #337 (line in Coconut source)
    return _coconut_tail_call_of(_add)(_without_key(s), FlowEntry(), s.at + 1, True)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_entry)  #337 (line in Coconut source)


if TYPE_CHECKING:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    def _dash(s: Scanner) -> Scanner:  #340 (line in Coconut source)

        if _is_document(s):  #342 (line in Coconut source)
            return _document(s, DocumentStart())  #342 (line in Coconut source)
        _coconut_case_s_0 = _coconut_sentinel  #343 (line in Coconut source)
        if not _is_blank(_coconut_case_s_0, _coconut_case_s_0.at + 1):  #343 (line in Coconut source)
            return _plain(_coconut_case_s_0)  #343 (line in Coconut source)
        _coconut_case_s_1 = _coconut_sentinel  #344 (line in Coconut source)
        return _add(  #344 (line in Coconut source)
            _without_key(_block_item(_coconut_case_s_1, "block sequence entries", BlockSequenceStart())), BlockEntry(), _coconut_case_s_1.at + 1, True)  #345 (line in Coconut source)


else:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'Scanner', "return": 'Scanner'})  #341 (line in Coconut source)
    def _dash(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #340 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #340 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #340 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #340 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #340 (line in Coconut source)
        if not _coconut_match_check_0:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #342 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #342 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_0 = True  #342 (line in Coconut source)
            if _coconut_match_check_0:  #342 (line in Coconut source)
                s = _coconut_match_set_name_s  #342 (line in Coconut source)
                if _is_document(s):  #342 (line in Coconut source)

                    return _coconut_tail_call_of(_document)(s, DocumentStart())  #342 (line in Coconut source)
                else:  #342 (line in Coconut source)
                    _coconut_match_check_0 = False  #342 (line in Coconut source)

        if not _coconut_match_check_0:  #343 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #343 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #343 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #343 (line in Coconut source)
                if not _coconut_match_kwargs:  #343 (line in Coconut source)
                    _coconut_match_check_0 = True  #343 (line in Coconut source)
            if _coconut_match_check_0:  #343 (line in Coconut source)
                s = _coconut_match_set_name_s  #343 (line in Coconut source)
                if not _is_blank(s, s.at + 1):  #343 (line in Coconut source)

                    return _coconut_tail_call_of(_plain)(s)  #343 (line in Coconut source)
                else:  #343 (line in Coconut source)
                    _coconut_match_check_0 = False  #343 (line in Coconut source)

        if not _coconut_match_check_0:  #344 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #344 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #344 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_2  #344 (line in Coconut source)
                if not _coconut_match_kwargs:  #344 (line in Coconut source)
                    _coconut_match_check_0 = True  #344 (line in Coconut source)
            if _coconut_match_check_0:  #344 (line in Coconut source)
                s = _coconut_match_set_name_s  #344 (line in Coconut source)

                return _coconut_tail_call_of(_add)(  #344 (line in Coconut source)
                    _without_key(_block_item(s, "block sequence entries", BlockSequenceStart())), BlockEntry(), s.at + 1, True)  #345 (line in Coconut source)



        if _coconut_match_check_0 is False:  #340 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dash:', _coconut_match_args, _coconut_match_kwargs)  #340 (line in Coconut source)




if TYPE_CHECKING:  #349 (line in Coconut source)
    @_coconut_tco  #349 (line in Coconut source)
    def _question(s: Scanner) -> Scanner:  #349 (line in Coconut source)

        if len(s.keys) > 1:  #351 (line in Coconut source)
            return _add(_without_key(s), Key(), s.at + 1, False)  #351 (line in Coconut source)
        if not _is_blank(s, s.at + 1):  #352 (line in Coconut source)
            return _plain(s)  #352 (line in Coconut source)
        _coconut_case_s_2 = _coconut_sentinel  #353 (line in Coconut source)
        return _add(_without_key(_block_item(_coconut_case_s_2, "mapping keys", BlockMappingStart())), Key(), _coconut_case_s_2.at + 1, True)  #353 (line in Coconut source)


else:  #349 (line in Coconut source)
    @_coconut_tco  #349 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'Scanner', "return": 'Scanner'})  #350 (line in Coconut source)
    def _question(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #349 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #349 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #349 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #349 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #349 (line in Coconut source)
        if not _coconut_match_check_1:  #351 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #351 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #351 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #351 (line in Coconut source)
                if not _coconut_match_kwargs:  #351 (line in Coconut source)
                    _coconut_match_check_1 = True  #351 (line in Coconut source)
            if _coconut_match_check_1:  #351 (line in Coconut source)
                s = _coconut_match_set_name_s  #351 (line in Coconut source)
                if len(s.keys) > 1:  #351 (line in Coconut source)

                    return _coconut_tail_call_of(_add)(_without_key(s), Key(), s.at + 1, False)  #351 (line in Coconut source)
                else:  #351 (line in Coconut source)
                    _coconut_match_check_1 = False  #351 (line in Coconut source)

        if not _coconut_match_check_1:  #352 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #352 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #352 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #352 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_4  #352 (line in Coconut source)
                if not _coconut_match_kwargs:  #352 (line in Coconut source)
                    _coconut_match_check_1 = True  #352 (line in Coconut source)
            if _coconut_match_check_1:  #352 (line in Coconut source)
                s = _coconut_match_set_name_s  #352 (line in Coconut source)
                if not _is_blank(s, s.at + 1):  #352 (line in Coconut source)

                    return _coconut_tail_call_of(_plain)(s)  #352 (line in Coconut source)
                else:  #352 (line in Coconut source)
                    _coconut_match_check_1 = False  #352 (line in Coconut source)

        if not _coconut_match_check_1:  #353 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #353 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #353 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #353 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_5  #353 (line in Coconut source)
                if not _coconut_match_kwargs:  #353 (line in Coconut source)
                    _coconut_match_check_1 = True  #353 (line in Coconut source)
            if _coconut_match_check_1:  #353 (line in Coconut source)
                s = _coconut_match_set_name_s  #353 (line in Coconut source)

                return _coconut_tail_call_of(_add)(_without_key(_block_item(s, "mapping keys", BlockMappingStart())), Key(), s.at + 1, True)  #353 (line in Coconut source)



        if _coconut_match_check_1 is False:  #349 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _question:', _coconut_match_args, _coconut_match_kwargs)  #349 (line in Coconut source)




@_coconut_tco  #356 (line in Coconut source)
def _block_item(s: Scanner, what: str, block: Kind) -> Scanner:  #356 (line in Coconut source)
    """Starts a block at this item of it, if there isn't one yet."""  #357 (line in Coconut source)
    if len(s.keys) > 1:  #358 (line in Coconut source)
        return s  #359 (line in Coconut source)
    if not s.allowed:  #360 (line in Coconut source)
        raise _failure(s.source, "", f"{what} are not allowed in this context", s.at)  #361 (line in Coconut source)
    return _coconut_tail_call_of(_roll)(s, block, s.taken + len(s.queue), s.at)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_item)  #356 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def _colon(s: Scanner) -> Scanner:  #365 (line in Coconut source)
    in_flow = len(s.keys) > 1  #366 (line in Coconut source)
    if not in_flow and not _is_blank(s, s.at + 1):  #367 (line in Coconut source)
        return _coconut_tail_call_of(_plain)(s)  #368 (line in Coconut source)
    key = s.keys[-1]  #369 (line in Coconut source)
    if key is None:  #370 (line in Coconut source)
# the value of a key that came after a ?, or of an empty one
        return _coconut_tail_call_of(_add)(_block_item(s, "mapping values", BlockMappingStart()), Value(), s.at + 1, not in_flow)  #372 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(_add, {1: Value(), 2: s.at + 1, 3: False}, 4, ())))(  #373 (line in Coconut source)
        ((_coconut_complex_partial(_roll, {1: BlockMappingStart(), 2: key.number, 3: key.at}, 4, ()))(  #375 (line in Coconut source)
        _insert(s, Key(), key.number, key.at)))  #374 (line in Coconut source)
        ._replace(keys=(*s.keys[:-1], None)))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_colon)  #365 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def _dot(s: Scanner) -> Scanner:  #381 (line in Coconut source)
    if _is_document(s):  #381 (line in Coconut source)
        return _coconut_tail_call_of(_document)(s, DocumentEnd())  #381 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(s)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dot)  #381 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def _name(s: Scanner, what: str, kind: _coconut.typing.Callable[[str], Kind]) -> Scanner:  #384 (line in Coconut source)
    m = _found(_anchor, s.source.text, s.at)  #385 (line in Coconut source)
    if not m.group(1) or m.group(2) is None:  #386 (line in Coconut source)
        raise _failure(  #387 (line in Coconut source)
            s.source, f"while scanning {what}", "did not find expected alphabetic or numeric character", m.end(1))  #388 (line in Coconut source)
    return _coconut_tail_call_of(_add)(_with_key(s), kind(m.group(1)), m.end(1), False)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #384 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _tag(s: Scanner) -> Scanner:  #393 (line in Coconut source)
    context = "while scanning a tag"  #394 (line in Coconut source)
    text = s.source.text  #395 (line in Coconut source)
    handle, suffix, end = _verbatim(s) if text.startswith("!<", s.at) else _shorthand(s)  #396 (line in Coconut source)
    if text[end] not in _BLANKS and not (len(s.keys) > 1 and text[end] == ","):  #397 (line in Coconut source)
        raise _failure(s.source, context, "did not find expected whitespace or line break", end)  #398 (line in Coconut source)
    return _coconut_tail_call_of(_add)(_with_key(s), TagName(handle, _unescape_uri(s, suffix)), end, False)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag)  #393 (line in Coconut source)


def _verbatim(s: Scanner) -> (_coconut.typing.Tuple[str, str, int]):  #402 (line in Coconut source)
    m = _found(_verbatim_tag, s.source.text, s.at)  #403 (line in Coconut source)
    if not m.group(1):  #404 (line in Coconut source)
        raise _failure(s.source, "while parsing a tag", "did not find expected tag URI", m.end())  #405 (line in Coconut source)
    if s.source.text[m.end()] != ">":  #406 (line in Coconut source)
        raise _failure(s.source, "while scanning a tag", "did not find the expected '>'", m.end())  #407 (line in Coconut source)
    return "", m.group(1), m.end() + 1  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_verbatim)  #402 (line in Coconut source)


def _shorthand(s: Scanner) -> (_coconut.typing.Tuple[str, str, int]):  #411 (line in Coconut source)
    m = _found(_tag_handle, s.source.text, s.at)  #412 (line in Coconut source)
    rest = _found(_uris, s.source.text, m.end())  #413 (line in Coconut source)
    if len(m.group()) > 1 and not rest.group():  #414 (line in Coconut source)
        raise _failure(s.source, "while parsing a tag", "did not find expected tag URI", rest.end())  #415 (line in Coconut source)
# ! on its own is a tag, not a handle
    return (m.group() if rest.group() else ""), rest.group() or "!", rest.end()  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shorthand)  #411 (line in Coconut source)


def _unescape_uri(s: Scanner, uri: str) -> str:  #420 (line in Coconut source)
    """With the bytes that are written %C3 in place."""  #421 (line in Coconut source)
    if "%" in _octets.sub("", uri):  #422 (line in Coconut source)
        raise _failure(s.source, "while parsing a tag", "did not find URI escaped octet", s.at)  #423 (line in Coconut source)
    try:  #424 (line in Coconut source)
        return _octets.sub((lambda m: bytes.fromhex(m.group().replace("%", "")).decode()), uri)  #425 (line in Coconut source)
    except UnicodeDecodeError:  #426 (line in Coconut source)
        raise _failure(s.source, "while parsing a tag", "found an incorrect leading UTF-8 octet", s.at) from None  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unescape_uri)  #420 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def _percent(s: Scanner) -> Scanner:  #430 (line in Coconut source)
    if s.source.column(s.at) != 0:  #431 (line in Coconut source)
        return _coconut_tail_call_of(_no_token)(s)  #432 (line in Coconut source)
    m = _found(_directive, s.source.text, s.at)  #433 (line in Coconut source)
    context = "while scanning a directive"  #434 (line in Coconut source)
    kind, end = _directive_value(s, m.group(1), m.end())  #435 (line in Coconut source)
    after = _found(_end_of_line, s.source.text, end)  #436 (line in Coconut source)
    if after.group(1) is None and s.source.text[after.end()] != "\0":  #437 (line in Coconut source)
        raise _failure(s.source, context, "did not find expected comment or line break", after.end())  #438 (line in Coconut source)
    return _coconut_tail_call_of(_add(_without_key(_unroll(s, -1)), kind, end, False)._replace)(at=after.end())  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #430 (line in Coconut source)


if TYPE_CHECKING:  #442 (line in Coconut source)
    def _directive_value(s: Scanner, name: str, at: int) -> (_coconut.typing.Tuple[Kind, int]):  #442 (line in Coconut source)

        if name == "YAML":  #444 (line in Coconut source)
            _coconut_case_match_to_3 = _version.match(s.source.text, at)  #445 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #446 (line in Coconut source)
            if TYPE_CHECKING:  #446 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #446 (line in Coconut source)
            if _coconut_case_match_to_3 is None:  #446 (line in Coconut source)
                _coconut_case_match_check_3 = True  #446 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #446 (line in Coconut source)
                raise _failure(  #447 (line in Coconut source)
                    s.source, "while scanning a %YAML directive", "did not find expected version number", at)  #448 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #450 (line in Coconut source)
                if TYPE_CHECKING:  #450 (line in Coconut source)
                    _coconut_case_m_0 = _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #450 (line in Coconut source)
                    try: assert _coconut_case_match_to_3 is not None  #450 (line in Coconut source)
                    finally: pass  #450 (line in Coconut source)
                _coconut_case_m_0 = _coconut_case_match_to_3  #450 (line in Coconut source)
                return VersionDirective(int(_coconut_case_m_0.group(1)), int(_coconut_case_m_0.group(2))), _coconut_case_m_0.end()  #451 (line in Coconut source)

            return None  #444 (line in Coconut source)
        if name == "TAG":  #452 (line in Coconut source)
            _coconut_case_match_to_4 = _tag_prefix.match(s.source.text, at)  #453 (line in Coconut source)
            _coconut_case_match_check_4 = False  # type: _coconut.bool  #454 (line in Coconut source)
            if TYPE_CHECKING:  #454 (line in Coconut source)
                _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #454 (line in Coconut source)
            if _coconut_case_match_to_4 is None:  #454 (line in Coconut source)
                _coconut_case_match_check_4 = True  #454 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #454 (line in Coconut source)
                raise _failure(  #455 (line in Coconut source)
                    s.source, "while scanning a %TAG directive", "did not find expected tag handle and prefix", at)  #456 (line in Coconut source)
            if _coconut_case_match_check_4 is False:  #458 (line in Coconut source)
                if TYPE_CHECKING:  #458 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #458 (line in Coconut source)
                    try: assert _coconut_case_match_to_4 is not None  #458 (line in Coconut source)
                    finally: pass  #458 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #458 (line in Coconut source)
                    _coconut_case_m_1 = _coconut_sentinel  #458 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_case_match_to_4  #458 (line in Coconut source)
                _coconut_case_match_check_4 = True  #458 (line in Coconut source)
                if _coconut_case_match_check_4:  #458 (line in Coconut source)
                    _coconut_case_m_1 = _coconut_match_set_name_m  #458 (line in Coconut source)
                if _coconut_case_match_check_4 and not (s.source.text[_coconut_case_m_1.end()] not in _BLANKS):  #458 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #458 (line in Coconut source)
                if _coconut_case_match_check_4 is True:  #458 (line in Coconut source)
                    if TYPE_CHECKING:  #458 (line in Coconut source)
                        assert s.source.text[_coconut_case_m_1.end()] not in _BLANKS  #458 (line in Coconut source)
                    raise _failure(  #459 (line in Coconut source)
                        s.source,  #460 (line in Coconut source)
                        "while scanning a %TAG directive",  #461 (line in Coconut source)
                        "did not find expected whitespace or line break",  #462 (line in Coconut source)
                        _coconut_case_m_1.end())  #463 (line in Coconut source)
            if _coconut_case_match_check_4 is False:  #465 (line in Coconut source)
                if TYPE_CHECKING:  #465 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #465 (line in Coconut source)
                    try: assert _coconut_case_match_to_4 is not None  #465 (line in Coconut source)
                    finally: pass  #465 (line in Coconut source)
                _coconut_case_m_1 = _coconut_case_match_to_4  #465 (line in Coconut source)
                return TagDirective(_coconut_case_m_1.group(1), _unescape_uri(s, _coconut_case_m_1.group(2))), _coconut_case_m_1.end()  #466 (line in Coconut source)

            return None  #452 (line in Coconut source)
        if name == "":  #467 (line in Coconut source)
            raise _failure(s.source, "while scanning a directive", "could not find expected directive name", at)  #468 (line in Coconut source)
        problem = "found unknown directive name" if _is_blank(s, at) else "found unexpected non-alphabetical character"  #470 (line in Coconut source)
        raise _failure(s.source, "while scanning a directive", problem, at)  #471 (line in Coconut source)


else:  #442 (line in Coconut source)
    @_coconut_match_params('2 s, name, at', {"s": 'Scanner', "name": 'str', "at": 'int', "return": '(_coconut.typing.Tuple[Kind, int])'})  #442 (line in Coconut source)
    def _directive_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #442 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #442 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #442 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #442 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #442 (line in Coconut source)
        if not _coconut_match_check_2:  #444 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #444 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("s" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("at" in _coconut_match_kwargs)):  #444 (line in Coconut source)
                if _coconut_match_args[1] == "YAML":  #444 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[0]  #444 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("at")  #444 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_match_temp_6  #444 (line in Coconut source)
                    if not _coconut_match_kwargs:  #444 (line in Coconut source)
                        _coconut_match_check_2 = True  #444 (line in Coconut source)
            if _coconut_match_check_2:  #444 (line in Coconut source)
                s = _coconut_match_set_name_s  #444 (line in Coconut source)
                at = _coconut_match_set_name_at  #444 (line in Coconut source)

                _coconut_case_match_to_3 = _version.match(s.source.text, at)  #445 (line in Coconut source)
                _coconut_case_match_check_3 = False  # type: _coconut.bool  #446 (line in Coconut source)
                if TYPE_CHECKING:  #446 (line in Coconut source)
                    _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #446 (line in Coconut source)
                if _coconut_case_match_to_3 is None:  #446 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #446 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #446 (line in Coconut source)
                    raise _failure(  #447 (line in Coconut source)
                        s.source, "while scanning a %YAML directive", "did not find expected version number", at)  #448 (line in Coconut source)
                if _coconut_case_match_check_3 is False:  #450 (line in Coconut source)
                    if TYPE_CHECKING:  #450 (line in Coconut source)
                        m = _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #450 (line in Coconut source)
                        try: assert _coconut_case_match_to_3 is not None  #450 (line in Coconut source)
                        finally: pass  #450 (line in Coconut source)
                    m = _coconut_case_match_to_3  #450 (line in Coconut source)
                    return VersionDirective(int(m.group(1)), int(m.group(2))), m.end()  #451 (line in Coconut source)

        if not _coconut_match_check_2:  #452 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #452 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("s" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("at" in _coconut_match_kwargs)):  #452 (line in Coconut source)
                if _coconut_match_args[1] == "TAG":  #452 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[0]  #452 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("at")  #452 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_match_temp_7  #452 (line in Coconut source)
                    if not _coconut_match_kwargs:  #452 (line in Coconut source)
                        _coconut_match_check_2 = True  #452 (line in Coconut source)
            if _coconut_match_check_2:  #452 (line in Coconut source)
                s = _coconut_match_set_name_s  #452 (line in Coconut source)
                at = _coconut_match_set_name_at  #452 (line in Coconut source)

                _coconut_case_match_to_4 = _tag_prefix.match(s.source.text, at)  #453 (line in Coconut source)
                _coconut_case_match_check_4 = False  # type: _coconut.bool  #454 (line in Coconut source)
                if TYPE_CHECKING:  #454 (line in Coconut source)
                    _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #454 (line in Coconut source)
                if _coconut_case_match_to_4 is None:  #454 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #454 (line in Coconut source)
                if _coconut_case_match_check_4 is True:  #454 (line in Coconut source)
                    raise _failure(  #455 (line in Coconut source)
                        s.source, "while scanning a %TAG directive", "did not find expected tag handle and prefix", at)  #456 (line in Coconut source)
                if _coconut_case_match_check_4 is False:  #458 (line in Coconut source)
                    if TYPE_CHECKING:  #458 (line in Coconut source)
                        _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #458 (line in Coconut source)
                        try: assert _coconut_case_match_to_4 is not None  #458 (line in Coconut source)
                        finally: pass  #458 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_sentinel  #458 (line in Coconut source)
                        m = _coconut_sentinel  #458 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_case_match_to_4  #458 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #458 (line in Coconut source)
                    if _coconut_case_match_check_4:  #458 (line in Coconut source)
                        m = _coconut_match_set_name_m  #458 (line in Coconut source)
                    if _coconut_case_match_check_4 and not (s.source.text[m.end()] not in _BLANKS):  #458 (line in Coconut source)
                        _coconut_case_match_check_4 = False  #458 (line in Coconut source)
                    if _coconut_case_match_check_4 is True:  #458 (line in Coconut source)
                        if TYPE_CHECKING:  #458 (line in Coconut source)
                            assert s.source.text[m.end()] not in _BLANKS  #458 (line in Coconut source)
                        raise _failure(  #459 (line in Coconut source)
                            s.source,  #460 (line in Coconut source)
                            "while scanning a %TAG directive",  #461 (line in Coconut source)
                            "did not find expected whitespace or line break",  #462 (line in Coconut source)
                            m.end())  #463 (line in Coconut source)
                if _coconut_case_match_check_4 is False:  #465 (line in Coconut source)
                    if TYPE_CHECKING:  #465 (line in Coconut source)
                        _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #465 (line in Coconut source)
                        try: assert _coconut_case_match_to_4 is not None  #465 (line in Coconut source)
                        finally: pass  #465 (line in Coconut source)
                    m = _coconut_case_match_to_4  #465 (line in Coconut source)
                    return TagDirective(m.group(1), _unescape_uri(s, m.group(2))), m.end()  #466 (line in Coconut source)

        if not _coconut_match_check_2:  #467 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #467 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("s" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("at" in _coconut_match_kwargs)):  #467 (line in Coconut source)
                if _coconut_match_args[1] == "":  #467 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[0]  #467 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("at")  #467 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_match_temp_8  #467 (line in Coconut source)
                    if not _coconut_match_kwargs:  #467 (line in Coconut source)
                        _coconut_match_check_2 = True  #467 (line in Coconut source)
            if _coconut_match_check_2:  #467 (line in Coconut source)
                s = _coconut_match_set_name_s  #467 (line in Coconut source)
                at = _coconut_match_set_name_at  #467 (line in Coconut source)

                raise _failure(s.source, "while scanning a directive", "could not find expected directive name", at)  #468 (line in Coconut source)

        if not _coconut_match_check_2:  #469 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #469 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("s" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("at" in _coconut_match_kwargs)):  #469 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[0]  #469 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("at")  #469 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_temp_9  #469 (line in Coconut source)
                if not _coconut_match_kwargs:  #469 (line in Coconut source)
                    _coconut_match_check_2 = True  #469 (line in Coconut source)
            if _coconut_match_check_2:  #469 (line in Coconut source)
                s = _coconut_match_set_name_s  #469 (line in Coconut source)
                at = _coconut_match_set_name_at  #469 (line in Coconut source)

                problem = "found unknown directive name" if _is_blank(s, at) else "found unexpected non-alphabetical character"  #470 (line in Coconut source)
                raise _failure(s.source, "while scanning a directive", problem, at)  #471 (line in Coconut source)



        if _coconut_match_check_2 is False:  #442 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _directive_value:', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)




def _no_token(s: Scanner) -> Scanner:  #474 (line in Coconut source)
    raise _failure(  #475 (line in Coconut source)
        s.source, "while scanning for the next token", "found character that cannot start any token", s.at)  #476 (line in Coconut source)


# Scalars:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_token)  #474 (line in Coconut source)


def _fold(breaks: str) -> str:  #483 (line in Coconut source)
    """What's left of the line breaks between two lines (and the blanks around them)."""  #484 (line in Coconut source)
    kept = breaks.replace(" ", "").replace("\t", "")  #485 (line in Coconut source)
    return kept if kept[0] != "\n" else kept[1:] or " "  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold)  #483 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def _plain(s: Scanner) -> Scanner:  #489 (line in Coconut source)
    """A scalar without quotes, which can go on over any number of lines that are further in."""  #490 (line in Coconut source)
    pieces, end, at = _plain_lines(s, len(s.keys) > 1, s.at, "", (), s.at)  #491 (line in Coconut source)
    after = _add(_with_key(s), Scalar("".join(pieces), Plain()), end, False)  #492 (line in Coconut source)
    if at == end:  #493 (line in Coconut source)
        return after  #493 (line in Coconut source)
    return _coconut_tail_call_of(after._replace)(at=at, allowed=True)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #489 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def _plain_lines(  #496 (line in Coconut source)
    s: Scanner, in_flow: bool, at: int, between: str, pieces: T.Tuple[str, ...], end: int  #497 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[T.Tuple[str, ...], int, int]):  #498 (line in Coconut source)
    """The pieces of a plain scalar, where it ends, and where to go on from."""  #499 (line in Coconut source)
    while True:  #496 (line in Coconut source)
        text = s.source.text  #500 (line in Coconut source)
        m = _found(_plain_flow if in_flow else _plain_block, text, at)  #501 (line in Coconut source)
        if in_flow and text[m.end()] == ":" and text[m.end() + 1] in ",?[]{}":  #502 (line in Coconut source)
            raise _failure(s.source, "while scanning a plain scalar", "found unexpected ':'", m.end())  #503 (line in Coconut source)
        if m.end() == at or between and _indicator.match(text, at) and s.source.column(at) == 0:  #504 (line in Coconut source)
            return pieces, end, at  #505 (line in Coconut source)
        joined = (*pieces, between, m.group())  #506 (line in Coconut source)
        fold = _folds.match(text, m.end())  #507 (line in Coconut source)
        if fold is None:  #508 (line in Coconut source)
            return joined, m.end(), m.end()  #509 (line in Coconut source)
        tab = _tab_first.search(fold.group())  #510 (line in Coconut source)
        if tab is not None and len(tab.group(1)) <= s.indent:  #511 (line in Coconut source)
            raise _failure(  #512 (line in Coconut source)
                s.source, "while scanning a plain scalar", "found a tab character that violates indentation", m.end())  #513 (line in Coconut source)
        if not in_flow and s.source.column(fold.end()) <= s.indent:  #515 (line in Coconut source)
            return joined, m.end(), fold.end()  #516 (line in Coconut source)
        try:  #517 (line in Coconut source)
            _coconut_tre_check_0 = _plain_lines is _coconut_recursive_func_2  #517 (line in Coconut source)
        except _coconut.NameError:  #517 (line in Coconut source)
            _coconut_tre_check_0 = False  #517 (line in Coconut source)
        if _coconut_tre_check_0:  #517 (line in Coconut source)
            (s, in_flow, at, between, pieces, end,) = (s, in_flow, fold.end(), _fold(fold.group(1)), joined, m.end(),)  #517 (line in Coconut source)
            continue  #517 (line in Coconut source)
        else:  #517 (line in Coconut source)
            return _coconut_tail_call_of(_plain_lines)(s, in_flow, fold.end(), _fold(fold.group(1)), joined, m.end())  #517 (line in Coconut source)
        return None  #496 (line in Coconut source)


_coconut_recursive_func_2 = _plain_lines  #496 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_lines)  #496 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def _quoted(s: Scanner, pattern: _re.Pattern[str], unquote: _coconut.typing.Callable[[Scanner, str], str], style: Style) -> Scanner:  #520 (line in Coconut source)
    context = "while scanning a quoted scalar"  #521 (line in Coconut source)
    m = pattern.match(s.source.text, s.at)  #522 (line in Coconut source)
    if m is None:  #523 (line in Coconut source)
        raise _failure(s.source, context, "found unexpected end of stream", len(s.source.text) - 4)  #524 (line in Coconut source)
    inside = _document_inside.search(s.source.text, s.at, m.end())  #525 (line in Coconut source)
    if inside is not None:  #526 (line in Coconut source)
        raise _failure(s.source, context, "found unexpected document indicator", inside.start())  #527 (line in Coconut source)
    return _coconut_tail_call_of(_add)(_with_key(s), Scalar(unquote(s, m.group(1)), style), m.end(), False)  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #520 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def _single_quoted(s: Scanner) -> Scanner:  #531 (line in Coconut source)
    return _coconut_tail_call_of(_quoted)(s, _single, lambda s, body: _folds.sub((lambda m: _fold(m.group(1))), body).replace("''", "'"), SingleQuoted())  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single_quoted)  #531 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def _double_quoted(s: Scanner) -> Scanner:  #535 (line in Coconut source)
    return _coconut_tail_call_of(_quoted)(  #536 (line in Coconut source)
        s,  #537 (line in Coconut source)
        _double,  #538 (line in Coconut source)
        lambda s, body: _escapes.sub(_coconut_partial(_unescape, s), body) if "\\" in body or "\n" in body else _folds.sub(  #539 (line in Coconut source)
            (lambda m: _fold(m.group(1))), body),  #540 (line in Coconut source)
        DoubleQuoted())  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_double_quoted)  #535 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def _unescape(s: Scanner, m: _re.Match[str]) -> str:  #546 (line in Coconut source)
    """What an escape sequence, or a line break, in a double-quoted scalar stands for."""  #547 (line in Coconut source)
    return _coconut_tail_call_of(_meaning)(s, m, *m.groups())  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unescape)  #546 (line in Coconut source)


if TYPE_CHECKING:  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def _meaning(s: Scanner, m: _re.Match[str], breaks: _coconut.typing.Optional[str], x: _coconut.typing.Optional[str], u: _coconut.typing.Optional[str], full: _coconut.typing.Optional[str], char: _coconut.typing.Optional[str], fold: _coconut.typing.Optional[str]) -> str:  #551 (line in Coconut source)

        if breaks is None and x is None and u is None and full is None and char is None:  #553 (line in Coconut source)
            return _fold(("" if fold is None else fold))  #553 (line in Coconut source)
        if breaks is None and x is None and u is None and full is None:  #554 (line in Coconut source)
            _coconut_case_char_0 = _coconut_sentinel  #554 (line in Coconut source)
            if _coconut_case_char_0 in _ESCAPED:  #554 (line in Coconut source)
                return _ESCAPED[("" if _coconut_case_char_0 is None else _coconut_case_char_0)]  #554 (line in Coconut source)
        if breaks is None and x is None and u is None and full is None:  #555 (line in Coconut source)
            _coconut_case_char_1 = _coconut_sentinel  #555 (line in Coconut source)
            _coconut_case_problem_0, at = (  #556 (line in Coconut source)
                ("did not find expected hexdecimal number", m.end())  #557 (line in Coconut source)
                if _coconut_case_char_1 in ("x", "u", "U")  #558 (line in Coconut source)
                else ("found unknown escape character", m.start()))  #559 (line in Coconut source)
            raise _failure(s.source, "while parsing a quoted scalar", _coconut_case_problem_0, s.at + 1 + at)  #561 (line in Coconut source)
        if breaks is None:  #562 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_u_0 = _coconut_case_full_0 = _coconut_sentinel  #562 (line in Coconut source)
            code = int(_coconut_case_x_0 or _coconut_case_u_0 or _coconut_case_full_0 or "", 16)  #563 (line in Coconut source)
            if 0xD800 <= code <= 0xDFFF or code > 0x10FFFF:  #564 (line in Coconut source)
                _coconut_case_problem_1 = "found invalid Unicode character escape code"  #565 (line in Coconut source)
                raise _failure(s.source, "while parsing a quoted scalar", _coconut_case_problem_1, s.at + 3 + m.start())  #566 (line in Coconut source)
            return chr(code)  #567 (line in Coconut source)
# the first break is escaped, and the others stay
        _coconut_case_breaks_0 = _coconut_sentinel  #569 (line in Coconut source)
        return (("" if _coconut_case_breaks_0 is None else _coconut_case_breaks_0))[1:].replace(" ", "").replace("\t", "")  #569 (line in Coconut source)


else:  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    @_coconut_match_params('0 s, m, breaks, x, u, full, char, fold', {"s": 'Scanner', "m": '_re.Match[str]', "breaks": '_coconut.typing.Optional[str]', "x": '_coconut.typing.Optional[str]', "u": '_coconut.typing.Optional[str]', "full": '_coconut.typing.Optional[str]', "char": '_coconut.typing.Optional[str]', "fold": '_coconut.typing.Optional[str]', "return": 'str'})  #552 (line in Coconut source)
    def _meaning(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #551 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #551 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #551 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #551 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #551 (line in Coconut source)
        if not _coconut_match_check_3:  #553 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #553 (line in Coconut source)
            if _coconut_match_args_len == 8 and not _coconut_match_kwargs or (7 <= _coconut_match_args_len <= 8) and ((_coconut_match_args_len > 7) != ("fold" in _coconut_match_kwargs)):  #553 (line in Coconut source)
                if (_coconut_match_args[2] is None) and (_coconut_match_args[3] is None) and (_coconut_match_args[4] is None) and (_coconut_match_args[5] is None) and (_coconut_match_args[6] is None):  #553 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[7] if _coconut_match_args_len > 7 else _coconut_match_kwargs.pop("fold")  #553 (line in Coconut source)
                    _coconut_match_set_name_fold = _coconut_match_temp_10  #553 (line in Coconut source)
                    if not _coconut_match_kwargs:  #553 (line in Coconut source)
                        _coconut_match_check_3 = True  #553 (line in Coconut source)
            if _coconut_match_check_3:  #553 (line in Coconut source)
                fold = _coconut_match_set_name_fold  #553 (line in Coconut source)

                return _coconut_tail_call_of(_fold)(("" if fold is None else fold))  #553 (line in Coconut source)

        if not _coconut_match_check_3:  #554 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #554 (line in Coconut source)
            if _coconut_match_args_len == 8 and not _coconut_match_kwargs or (_coconut_match_args_len == 8) and ("char" not in _coconut_match_kwargs):  #554 (line in Coconut source)
                if (_coconut_match_args[2] is None) and (_coconut_match_args[3] is None) and (_coconut_match_args[4] is None) and (_coconut_match_args[5] is None):  #554 (line in Coconut source)
                    _coconut_match_set_name_char = _coconut_match_args[6]  #554 (line in Coconut source)
                    if not _coconut_match_kwargs:  #554 (line in Coconut source)
                        _coconut_match_check_3 = True  #554 (line in Coconut source)
            if _coconut_match_check_3:  #554 (line in Coconut source)
                char = _coconut_match_set_name_char  #554 (line in Coconut source)
                if char in _ESCAPED:  #554 (line in Coconut source)

                    return _ESCAPED[("" if char is None else char)]  #554 (line in Coconut source)
                else:  #554 (line in Coconut source)
                    _coconut_match_check_3 = False  #554 (line in Coconut source)

        if not _coconut_match_check_3:  #555 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #555 (line in Coconut source)
            if _coconut_match_args_len == 8 and not _coconut_match_kwargs or (_coconut_match_args_len == 8) and ("s" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs) and ("char" not in _coconut_match_kwargs):  #555 (line in Coconut source)
                if (_coconut_match_args[2] is None) and (_coconut_match_args[3] is None) and (_coconut_match_args[4] is None) and (_coconut_match_args[5] is None):  #555 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[0]  #555 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[1]  #555 (line in Coconut source)
                    _coconut_match_set_name_char = _coconut_match_args[6]  #555 (line in Coconut source)
                    if not _coconut_match_kwargs:  #555 (line in Coconut source)
                        _coconut_match_check_3 = True  #555 (line in Coconut source)
            if _coconut_match_check_3:  #555 (line in Coconut source)
                s = _coconut_match_set_name_s  #555 (line in Coconut source)
                m = _coconut_match_set_name_m  #555 (line in Coconut source)
                char = _coconut_match_set_name_char  #555 (line in Coconut source)

                problem, at = (  #556 (line in Coconut source)
                    ("did not find expected hexdecimal number", m.end())  #557 (line in Coconut source)
                    if char in ("x", "u", "U")  #558 (line in Coconut source)
                    else ("found unknown escape character", m.start()))  #559 (line in Coconut source)
                raise _failure(s.source, "while parsing a quoted scalar", problem, s.at + 1 + at)  #561 (line in Coconut source)

        if not _coconut_match_check_3:  #562 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #562 (line in Coconut source)
            if _coconut_match_args_len == 8 and not _coconut_match_kwargs or (_coconut_match_args_len == 8) and ("s" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs) and ("u" not in _coconut_match_kwargs) and ("full" not in _coconut_match_kwargs):  #562 (line in Coconut source)
                if _coconut_match_args[2] is None:  #562 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[0]  #562 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[1]  #562 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[3]  #562 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_args[4]  #562 (line in Coconut source)
                    _coconut_match_set_name_full = _coconut_match_args[5]  #562 (line in Coconut source)
                    if not _coconut_match_kwargs:  #562 (line in Coconut source)
                        _coconut_match_check_3 = True  #562 (line in Coconut source)
            if _coconut_match_check_3:  #562 (line in Coconut source)
                s = _coconut_match_set_name_s  #562 (line in Coconut source)
                m = _coconut_match_set_name_m  #562 (line in Coconut source)
                x = _coconut_match_set_name_x  #562 (line in Coconut source)
                u = _coconut_match_set_name_u  #562 (line in Coconut source)
                full = _coconut_match_set_name_full  #562 (line in Coconut source)

                code = int(x or u or full or "", 16)  #563 (line in Coconut source)
                if 0xD800 <= code <= 0xDFFF or code > 0x10FFFF:  #564 (line in Coconut source)
                    problem = "found invalid Unicode character escape code"  #565 (line in Coconut source)
                    raise _failure(s.source, "while parsing a quoted scalar", problem, s.at + 3 + m.start())  #566 (line in Coconut source)
                return chr(code)  #567 (line in Coconut source)


        if not _coconut_match_check_3:  #569 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #569 (line in Coconut source)
            if _coconut_match_args_len == 8 and not _coconut_match_kwargs or (_coconut_match_args_len == 8) and ("breaks" not in _coconut_match_kwargs):  #569 (line in Coconut source)
                _coconut_match_set_name_breaks = _coconut_match_args[2]  #569 (line in Coconut source)
                if not _coconut_match_kwargs:  #569 (line in Coconut source)
                    _coconut_match_check_3 = True  #569 (line in Coconut source)
            if _coconut_match_check_3:  #569 (line in Coconut source)
                breaks = _coconut_match_set_name_breaks  #569 (line in Coconut source)

                return _coconut_tail_call_of((("" if breaks is None else breaks))[1:].replace(" ", "").replace)("\t", "")  #569 (line in Coconut source)



        if _coconut_match_check_3 is False:  #551 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _meaning:', _coconut_match_args, _coconut_match_kwargs)  #551 (line in Coconut source)




@_coconut_tco  #572 (line in Coconut source)
def _block(s: Scanner, style: Style) -> Scanner:  #572 (line in Coconut source)
    """A scalar after | or >, whose text is all of the lines that are further in."""  #573 (line in Coconut source)
    context = "while scanning a block scalar"  #574 (line in Coconut source)
    text = s.source.text  #575 (line in Coconut source)
    header = _found(_block_header, text, s.at)  #576 (line in Coconut source)
    increment = header.group(2) or header.group(3)  #577 (line in Coconut source)
    if increment == "0":  #578 (line in Coconut source)
        raise _failure(  #579 (line in Coconut source)
            s.source, context, "found an indentation indicator equal to 0", max(header.span(2)[0], header.span(3)[0]))  #580 (line in Coconut source)
    if text[header.end()] not in _BREAKS and text[header.end()] != "\0":  #582 (line in Coconut source)
        raise _failure(s.source, context, "did not find expected comment or line break", header.end())  #583 (line in Coconut source)
    start = min(header.end() + 1, len(text) - 4)  #584 (line in Coconut source)
    indent = _found_indent(s, start) if increment is None else max(s.indent, 0) + int(increment)  #585 (line in Coconut source)
    lines, margin = _lines_at(indent)  #586 (line in Coconut source)
    end = _end(lines, text, start)  #587 (line in Coconut source)
    if (  #588 (line in Coconut source)
        _found(_leading_lines, text, end).end() - end < indent  #589 (line in Coconut source)
        and text[_found(_leading_lines, text, end).end()] == "\t"):  #590 (line in Coconut source)
        raise _failure(s.source, context, "found a tab character where an indentation space is expected", end)  #592 (line in Coconut source)
    whole = margin.sub("", text[start:end])  #593 (line in Coconut source)
    last = T.cast(_re.Match[str], _trailing_breaks.search(whole)).start()  #594 (line in Coconut source)
    body = whole[:last]  #595 (line in Coconut source)
    folded = body if style == Literal() else _folded_break.sub((lambda m: m.group(1) + (m.group(2) or " ")), body)  #596 (line in Coconut source)
    kept = whole[last:]  #597 (line in Coconut source)
    _coconut_case_match_to_5 = header.group(1) or header.group(4)  #598 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #599 (line in Coconut source)
    if TYPE_CHECKING:  #599 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #599 (line in Coconut source)
    if _coconut_case_match_to_5 == "+":  #599 (line in Coconut source)
        _coconut_case_match_check_5 = True  #599 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #599 (line in Coconut source)
        return _coconut_tail_call_of(_add)(_without_key(s), Scalar(folded + kept, style), end, True)  #600 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #601 (line in Coconut source)
        if TYPE_CHECKING:  #601 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #601 (line in Coconut source)
        if _coconut_case_match_to_5 == "-":  #601 (line in Coconut source)
            _coconut_case_match_check_5 = True  #601 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #601 (line in Coconut source)
            return _coconut_tail_call_of(_add)(_without_key(s), Scalar(folded, style), end, True)  #602 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #603 (line in Coconut source)
        return _coconut_tail_call_of(_add)(_without_key(s), Scalar(folded + kept[:1] if folded else "", style), end, True)  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #572 (line in Coconut source)


def _found_indent(s: Scanner, start: int) -> int:  #607 (line in Coconut source)
    """The indentation of a block scalar's first line, or of the longest blank line before it."""  #608 (line in Coconut source)
    leading = _found(_leading_lines, s.source.text, start)  #609 (line in Coconut source)
    if s.source.text[leading.end()] == "\t":  #610 (line in Coconut source)
        raise _failure(  #611 (line in Coconut source)
            s.source,  #612 (line in Coconut source)
            "while scanning a block scalar",  #613 (line in Coconut source)
            "found a tab character where an indentation space is expected",  #614 (line in Coconut source)
            leading.end())  #615 (line in Coconut source)
    return max(s.indent + 1, 1, *((map)(len, _break.split(leading.group()))))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found_indent)  #607 (line in Coconut source)


@memoize(maxsize=64)  #620 (line in Coconut source)
def _lines_at(indent: int) -> (_coconut.typing.Tuple[_re.Pattern[str], _re.Pattern[str]]):  #621 (line in Coconut source)
    """What matches the lines of a block scalar with this much indentation, and the indentation itself."""  #622 (line in Coconut source)
    return (  #623 (line in Coconut source)
        _re.compile(fr"(?: {{0,{indent}}}{_BREAK}| {{{indent}}}[^\n\u2028\u2029\0]+(?:{_BREAK}|(?=\0)))*"),  #624 (line in Coconut source)
        _re.compile(fr"(?:\A|(?<={_BREAK})) {{1,{indent}}}"))  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines_at)  #620 (line in Coconut source)


_STARTS: frozendict[str, _coconut.typing.Callable[[Scanner], Scanner]] = frozendict({  #629 (line in Coconut source)
    "\0": _stream_end,  #630 (line in Coconut source)
    "%": _percent,  #631 (line in Coconut source)
    "-": _dash,  #632 (line in Coconut source)
    ".": _dot,  #633 (line in Coconut source)
    "[": _coconut_partial(_open_flow, FlowSequenceStart()),  #634 (line in Coconut source)
    "{": _coconut_partial(_open_flow, FlowMappingStart()),  #635 (line in Coconut source)
    "]": _coconut_partial(_close_flow, FlowSequenceEnd()),  #636 (line in Coconut source)
    "}": _coconut_partial(_close_flow, FlowMappingEnd()),  #637 (line in Coconut source)
    ",": _flow_entry,  #638 (line in Coconut source)
    "?": _question,  #639 (line in Coconut source)
    ":": _colon,  #640 (line in Coconut source)
    "*": _coconut_complex_partial(_name, {1: "an alias", 2: lambda x: Alias(x)}, 3, ()),  #641 (line in Coconut source)
    "&": _coconut_complex_partial(_name, {1: "an anchor", 2: lambda x: AnchorName(x)}, 3, ()),  #642 (line in Coconut source)
    "!": _tag,  #643 (line in Coconut source)
    "|": lambda s: _no_token(s) if len(s.keys) > 1 else _block(s, Literal()),  #644 (line in Coconut source)
    ">": lambda s: _no_token(s) if len(s.keys) > 1 else _block(s, Folded()),  #645 (line in Coconut source)
    "'": _single_quoted,  #646 (line in Coconut source)
    '"': _double_quoted,  #647 (line in Coconut source)
    "\t": _no_token,  #648 (line in Coconut source)
    "@": _no_token,  #649 (line in Coconut source)
    "`": _no_token})  #650 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #629 (line in Coconut source)


__all__ = ["Kind", "Token", "Scanner", "scanner", "next_token", "drop_token"]  #654 (line in Coconut source)
