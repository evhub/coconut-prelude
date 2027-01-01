#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7a95e555

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/Colour/Chunk/Parsing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Colour.Chunk.Parsing: what a program printed for a terminal, as chunks (the
safe-coloured-text-parsing package).

    parseAnsiChunks(noStyle, "a \\x1b[31mred\\x1b[m word")
    # (noStyle, [chunk("a "), fore(red, "red"), chunk(" word")])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re as _re  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.Text.Colour.Chunk import Chunk  #12 (line in Coconut source)
from prelude.Text.Colour.Chunk import ChunkStyle  #12 (line in Coconut source)
from prelude.Text.Colour.Chunk import Colour  #12 (line in Coconut source)
from prelude.Text.Colour.Chunk import Colour24Bit  #12 (line in Coconut source)
from prelude.Text.Colour.Chunk import Colour8  #12 (line in Coconut source)
from prelude.Text.Colour.Chunk import Colour8Bit  #12 (line in Coconut source)
from prelude.Text.Colour.Code import BoldIntensity  #20 (line in Coconut source)
from prelude.Text.Colour.Code import Bright  #20 (line in Coconut source)
from prelude.Text.Colour.Code import Dull  #20 (line in Coconut source)
from prelude.Text.Colour.Code import DoubleUnderline  #20 (line in Coconut source)
from prelude.Text.Colour.Code import FaintIntensity  #20 (line in Coconut source)
from prelude.Text.Colour.Code import NoBlinking  #20 (line in Coconut source)
from prelude.Text.Colour.Code import NormalIntensity  #20 (line in Coconut source)
from prelude.Text.Colour.Code import NoUnderline  #20 (line in Coconut source)
from prelude.Text.Colour.Code import RapidBlinking  #20 (line in Coconut source)
from prelude.Text.Colour.Code import SingleUnderline  #20 (line in Coconut source)
from prelude.Text.Colour.Code import SlowBlinking  #20 (line in Coconut source)
from prelude.Text.Colour.Code import terminalColourFromIndex  #20 (line in Coconut source)


class _coconut_union_OscCommand(_coconut.union_base):  #36 (line in Coconut source)
    """
    data OscCommand = OscHyperlink Text Text | OscOther Word Text
    -- an Operating System Command: a link's parameters and where it goes, or any
    --  other command's number and parameters
    """  #41 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OscHyperlink], _coconut.typing.Type[OscOther]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OscCommand]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('OscHyperlink', 'OscOther')  #36 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_OscCommand = _coconut.class_named(_coconut_py_str('OscCommand'))(_coconut_union_OscCommand)  #36 (line in Coconut source)
class OscHyperlink(_coconut_union_OscCommand, _coconut.NamedTuple("OscHyperlink", [("params", 'str'), ("url", 'str')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('params', 'url')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        params: str  #43 (line in Coconut source)
        url: str  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (params, url,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('params', 'url'))  #43 (line in Coconut source)
class OscOther(_coconut_union_OscCommand, _coconut.NamedTuple("OscOther", [("number", 'int'), ("params", 'str')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('number', 'params')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        number: int  #44 (line in Coconut source)
        params: str  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, params,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'params'))  #44 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    OscCommand: _coconut.typing.TypeAlias = OscHyperlink | OscOther  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_OscCommand.__union_variants__ = (OscHyperlink, OscOther)  #36 (line in Coconut source)
    _coconut_union_OscCommand.__union__ = _coconut_union_OscCommand  #36 (line in Coconut source)
    OscCommand = _coconut_union_OscCommand  #36 (line in Coconut source)

class _coconut_union_AnsiToken(_coconut.union_base):  #47 (line in Coconut source)
    """
    data AnsiToken = PlainText Text | SgrSequence [Word8] | OtherCsiSequence | OscSequence OscCommand | CarriageReturn
    """  #50 (line in Coconut source)

    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PlainText], _coconut.typing.Type[SgrSequence], _coconut.typing.Type[OtherCsiSequence], _coconut.typing.Type[OscSequence], _coconut.typing.Type[CarriageReturn]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnsiToken]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('PlainText', 'SgrSequence', 'OtherCsiSequence', 'OscSequence', 'CarriageReturn')  #47 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnsiToken = _coconut.class_named(_coconut_py_str('AnsiToken'))(_coconut_union_AnsiToken)  #47 (line in Coconut source)
class PlainText(_coconut_union_AnsiToken, _coconut.NamedTuple("PlainText", [("text", 'str')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('text',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        text: str  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #52 (line in Coconut source)
class SgrSequence(_coconut_union_AnsiToken, _coconut.NamedTuple("SgrSequence", [("params", '_coconut.typing.Sequence[int]')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('params',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        params: _coconut.typing.Sequence[int]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (params,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('params',))  #53 (line in Coconut source)
class OtherCsiSequence(_coconut_union_AnsiToken, _coconut.collections.namedtuple("OtherCsiSequence", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class OscSequence(_coconut_union_AnsiToken, _coconut.NamedTuple("OscSequence", [("command", 'OscCommand')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('command',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        command: OscCommand  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('command',))  #55 (line in Coconut source)
class CarriageReturn(_coconut_union_AnsiToken, _coconut.collections.namedtuple("CarriageReturn", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)



if TYPE_CHECKING:  #47 (line in Coconut source)
    AnsiToken: _coconut.typing.TypeAlias = PlainText | SgrSequence | OtherCsiSequence | OscSequence | CarriageReturn  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_AnsiToken.__union_variants__ = (PlainText, SgrSequence, OtherCsiSequence, OscSequence, CarriageReturn)  #47 (line in Coconut source)
    _coconut_union_AnsiToken.__union__ = _coconut_union_AnsiToken  #47 (line in Coconut source)
    AnsiToken = _coconut_union_AnsiToken  #47 (line in Coconut source)

_TOKEN = _re.compile(  #59 (line in Coconut source)
    r"""
    \x1b\[ (?P<csi> [0-9;]* (?P<other> [\x20-\x2f] [0-9;\x20-\x2f]* )? ) (?P<final> [\x40-\x7e] )
    | \x1b\] (?P<number> [0-9]* ) ;? (?P<params> [^\x1b\x07]* ) (?: \x1b\\ | \x07 )?
    | (?P<escape> \x1b\[? )
    | (?P<return> \r )
    | (?P<text> [^\x1b\r]+ )
    """,  #66 (line in Coconut source)
    _re.VERBOSE)  #67 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    def _token(kind: _coconut.typing.Optional[str], found: T.Any) -> AnsiToken:  #71 (line in Coconut source)

        if kind == "final":  #74 (line in Coconut source)
            _coconut_case_found_0 = found  #76 (line in Coconut source)
            if _coconut_case_found_0["final"] == "m" and _coconut_case_found_0["other"] is None:  #76 (line in Coconut source)
                return SgrSequence([  #77 (line in Coconut source)
                    int(n) for n in _coconut_case_found_0["csi"].split(";") if n and int(n) <= 255])  #78 (line in Coconut source)
        if kind == "final":  #80 (line in Coconut source)
            return OtherCsiSequence()  #80 (line in Coconut source)
        if kind == "params":  #81 (line in Coconut source)
            return OscSequence(  #81 (line in Coconut source)
                _command(int(found["number"] or 0), found["params"]))  #82 (line in Coconut source)
        if kind == "return":  #84 (line in Coconut source)
            return CarriageReturn()  #84 (line in Coconut source)
        return PlainText(found[0])  #85 (line in Coconut source)


else:  #71 (line in Coconut source)
    @_coconut_match_params('1 kind, found', {"kind": '_coconut.typing.Optional[str]', "found": 'T.Any', "return": 'AnsiToken'})  #71 (line in Coconut source)
    def _token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                if _coconut_match_args[0] == "final":  #73 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #73 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_0  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                found = _coconut_match_set_name_found  #73 (line in Coconut source)
                if found["final"] == "m" and found["other"] is None:  #76 (line in Coconut source)

                    return SgrSequence([  #77 (line in Coconut source)
                        int(n) for n in found["csi"].split(";") if n and int(n) <= 255])  #78 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut_match_check_0 = False  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 2:  #80 (line in Coconut source)
                if _coconut_match_args[0] == "final":  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)

                return OtherCsiSequence()  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                if _coconut_match_args[0] == "params":  #81 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #81 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_1  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                found = _coconut_match_set_name_found  #81 (line in Coconut source)

                return OscSequence(  #81 (line in Coconut source)
                    _command(int(found["number"] or 0), found["params"]))  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 2:  #84 (line in Coconut source)
                if _coconut_match_args[0] == "return":  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)

                return CarriageReturn()  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #85 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_2  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                found = _coconut_match_set_name_found  #85 (line in Coconut source)

                return PlainText(found[0])  #85 (line in Coconut source)



        if _coconut_match_check_0 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




if TYPE_CHECKING:  #88 (line in Coconut source)
    def _command(number: int, params: str) -> OscCommand:  #88 (line in Coconut source)

        if number == 8:  #90 (line in Coconut source)
            return OscHyperlink(*(  #90 (line in Coconut source)
                params.split(";", 1) if ";" in params else ("", params)))  #91 (line in Coconut source)
        return OscOther(number, params)  #93 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_match_params('0 number, params', {"number": 'int', "params": 'str', "return": 'OscCommand'})  #88 (line in Coconut source)
    def _command(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("params" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                if _coconut_match_args[0] == 8:  #90 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("params")  #90 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_3  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                params = _coconut_match_set_name_params  #90 (line in Coconut source)

                return OscHyperlink(*(  #90 (line in Coconut source)
                    params.split(";", 1) if ";" in params else ("", params)))  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("number" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("params" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("number")  #93 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("params")  #93 (line in Coconut source)
                _coconut_match_set_name_number = _coconut_match_temp_4  #93 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_5  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                number = _coconut_match_set_name_number  #93 (line in Coconut source)
                params = _coconut_match_set_name_params  #93 (line in Coconut source)

                return OscOther(number, params)  #93 (line in Coconut source)



        if _coconut_match_check_1 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _command', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




def parseAnsiTokens(text: str) -> _coconut.typing.Sequence[AnsiToken]:  #96 (line in Coconut source)
    """
    parseAnsiTokens :: Text -> [AnsiToken]
    """  #99 (line in Coconut source)
    return [_token(found.lastgroup, found) for found in _TOKEN.finditer(text)]  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAnsiTokens)  #96 (line in Coconut source)


def tokensToChunks(style: ChunkStyle, tokens: _coconut.typing.Sequence[AnsiToken]) -> (_coconut.typing.Tuple[ChunkStyle, _coconut.typing.Sequence[Chunk]]):  #103 (line in Coconut source)
    """
    tokensToChunks :: ChunkStyle -> [AnsiToken] -> (ChunkStyle, [Chunk])
    -- the chunks, after something in style, and the style that's left at the end
    """  #107 (line in Coconut source)
    _coconut_where_styles_0 = (  #116 (line in Coconut source)
        (list)(  #119 (line in Coconut source)
        (scan)(_styled, tokens, style)))  #118 (line in Coconut source)


    return (  #108 (line in Coconut source)
        _coconut_where_styles_0[-1], [  #109 (line in Coconut source)
            Chunk(text, now)  #111 (line in Coconut source)
            for now, token, following in zip(_coconut_where_styles_0, tokens, [*tokens[1:], None])  #112 (line in Coconut source)
            for text in _shown(token, following)])  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokensToChunks)  #103 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def _styled(style: ChunkStyle, token: AnsiToken) -> ChunkStyle:  #123 (line in Coconut source)
        """The style after a token."""  #123 (line in Coconut source)

        if _coconut.isinstance(token, SgrSequence):  #126 (line in Coconut source)
            params = token.params  #126 (line in Coconut source)
            return applySGRParams(style, params)  #126 (line in Coconut source)
        if _coconut.isinstance(token, OscSequence) and _coconut.isinstance(token.command, OscHyperlink) and _coconut.bool():  #127 (line in Coconut source)
            url = token.command.url  #127 (line in Coconut source)
            return style._replace(  #127 (line in Coconut source)
                hyperlink=url or None)  #128 (line in Coconut source)
        return style  #130 (line in Coconut source)


else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('2 style, token', {"style": 'ChunkStyle', "token": 'AnsiToken', "return": 'ChunkStyle'})  #123 (line in Coconut source)
    def _styled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """The style after a token."""  #123 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not _coconut_match_check_2:  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SgrSequence):  #126 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is SgrSequence and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, SgrSequence, 'SgrSequence', 1)  #126 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_params = _coconut_match_temp_7[0]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_2 = True  #126 (line in Coconut source)
            if _coconut_match_check_2:  #126 (line in Coconut source)
                style = _coconut_match_set_name_style  #126 (line in Coconut source)
                params = _coconut_match_set_name_params  #126 (line in Coconut source)

                return _coconut_tail_call_of(applySGRParams)(style, params)  #126 (line in Coconut source)

        if not _coconut_match_check_2:  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #127 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_args[0]  #127 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, OscSequence):  #127 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is OscSequence and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, OscSequence, 'OscSequence', 1)  #127 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #127 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #127 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, OscHyperlink):  #127 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is OscHyperlink and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, OscHyperlink, 'OscHyperlink', 2)  #127 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #127 (line in Coconut source)
                                _coconut_match_set_name_url = _coconut_match_temp_11[1]  #127 (line in Coconut source)
                                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                                    _coconut_match_check_2 = True  #127 (line in Coconut source)
            if _coconut_match_check_2:  #127 (line in Coconut source)
                style = _coconut_match_set_name_style  #127 (line in Coconut source)
                url = _coconut_match_set_name_url  #127 (line in Coconut source)

                return _coconut_tail_call_of(style._replace)(  #127 (line in Coconut source)
                    hyperlink=url or None)  #128 (line in Coconut source)

        if not _coconut_match_check_2:  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_args[0]  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_2 = True  #130 (line in Coconut source)
            if _coconut_match_check_2:  #130 (line in Coconut source)
                style = _coconut_match_set_name_style  #130 (line in Coconut source)

                return style  #130 (line in Coconut source)



        if _coconut_match_check_2 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _styled', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




if TYPE_CHECKING:  #133 (line in Coconut source)
    def _shown(token: AnsiToken, following: _coconut.typing.Optional[AnsiToken]) -> _coconut.typing.Sequence[str]:  #133 (line in Coconut source)
        """A token's text. (When a line is printed over the one before, it's shown below it.)"""  #133 (line in Coconut source)

        if _coconut.isinstance(token, PlainText):  #136 (line in Coconut source)
            text = token.text  #136 (line in Coconut source)
            return [text,]  #136 (line in Coconut source)
        if _coconut.isinstance(token, CarriageReturn) and _coconut.isinstance(following, PlainText):  #137 (line in Coconut source)
            return ["\n",]  #137 (line in Coconut source)
        return []  #138 (line in Coconut source)


else:  #133 (line in Coconut source)
    @_coconut_match_params('2 token, following', {"token": 'AnsiToken', "following": '_coconut.typing.Optional[AnsiToken]', "return": '_coconut.typing.Sequence[str]'})  #133 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """A token's text. (When a line is printed over the one before, it's shown below it.)"""  #133 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        if not _coconut_match_check_3:  #136 (line in Coconut source)
            if _coconut_match_args_len == 2:  #136 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, PlainText):  #136 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is PlainText and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, PlainText, 'PlainText', 1)  #136 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_13[0]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_3 = True  #136 (line in Coconut source)
            if _coconut_match_check_3:  #136 (line in Coconut source)
                text = _coconut_match_set_name_text  #136 (line in Coconut source)

                return [text,]  #136 (line in Coconut source)

        if not _coconut_match_check_3:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2:  #137 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #137 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_14, CarriageReturn)) and (_coconut.isinstance(_coconut_match_temp_15, PlainText)):  #137 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is CarriageReturn and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, CarriageReturn, 'CarriageReturn', 0)  #137 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is PlainText and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, PlainText, 'PlainText', 1)  #137 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_3 = True  #137 (line in Coconut source)
            if _coconut_match_check_3:  #137 (line in Coconut source)

                return ["\n",]  #137 (line in Coconut source)

        if not _coconut_match_check_3:  #138 (line in Coconut source)
            if _coconut_match_args_len == 2:  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_3 = True  #138 (line in Coconut source)
            if _coconut_match_check_3:  #138 (line in Coconut source)

                return []  #138 (line in Coconut source)



        if _coconut_match_check_3 is False:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)




@_coconut_tco  #141 (line in Coconut source)
def parseAnsiChunks(style: ChunkStyle, text: str) -> (_coconut.typing.Tuple[ChunkStyle, _coconut.typing.Sequence[Chunk]]):  #141 (line in Coconut source)
    """
    parseAnsiChunks :: ChunkStyle -> Text -> (ChunkStyle, [Chunk])
    -- the style to start with and the one at the end are for going on with more
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(tokensToChunks)(style, parseAnsiTokens(text))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAnsiChunks)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def applySGRParams(style: ChunkStyle, params: _coconut.typing.Sequence[int]) -> ChunkStyle:  #149 (line in Coconut source)
    """
    applySGRParams :: ChunkStyle -> [Word8] -> ChunkStyle
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(style, tuple(params) or (0,))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applySGRParams)  #149 (line in Coconut source)


_SIMPLE: dict[int, dict[str, T.Any]] = {  #156 (line in Coconut source)
    1: {"consoleIntensity": BoldIntensity()},  #157 (line in Coconut source)
    2: {"consoleIntensity": FaintIntensity()},  #158 (line in Coconut source)
    3: {"italic": True},  #159 (line in Coconut source)
    4: {"underlining": SingleUnderline()},  #160 (line in Coconut source)
    5: {"blinking": SlowBlinking()},  #161 (line in Coconut source)
    6: {"blinking": RapidBlinking()},  #162 (line in Coconut source)
    7: {"swapForegroundBackground": True},  #163 (line in Coconut source)
    8: {"concealed": True},  #164 (line in Coconut source)
    9: {"strikethrough": True},  #165 (line in Coconut source)
    21: {"underlining": DoubleUnderline()},  #166 (line in Coconut source)
    22: {"consoleIntensity": NormalIntensity()},  #167 (line in Coconut source)
    23: {"italic": False},  #168 (line in Coconut source)
    24: {"underlining": NoUnderline()},  #169 (line in Coconut source)
    25: {"blinking": NoBlinking()},  #170 (line in Coconut source)
    27: {"swapForegroundBackground": False},  #171 (line in Coconut source)
    28: {"concealed": False},  #172 (line in Coconut source)
    29: {"strikethrough": False},  #173 (line in Coconut source)
    39: {"foreground": None},  #174 (line in Coconut source)
    49: {"background": None},  #175 (line in Coconut source)
    53: {"overlined": True},  #176 (line in Coconut source)
    55: {"overlined": False}}  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)

_LAYERS = {38: "foreground", 48: "background"}  #180 (line in Coconut source)

# each colour's number, with the name of the layer
_COLOURS: dict[int, (_coconut.typing.Tuple[str, Colour])] = {  #183 (line in Coconut source)
    start + i: (layer, Colour8(intensity, T.cast(T.Any, terminalColourFromIndex(i))))  #184 (line in Coconut source)
    for start, layer, intensity in (  #185 (line in Coconut source)
        (30, "foreground", Dull()),  #186 (line in Coconut source)
        (40, "background", Dull()),  #187 (line in Coconut source)
        (90, "foreground", Bright()),  #188 (line in Coconut source)
        (100, "background", Bright()))  #189 (line in Coconut source)
    for i in range(8)}  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def _changed(style: ChunkStyle, params: T.Tuple[int, ...]) -> ChunkStyle:  #195 (line in Coconut source)

        if _coconut.bool():  #197 (line in Coconut source)
            return style  #197 (line in Coconut source)
        # (terminals don't end a link here, though Haskell's package does)
        _coconut.must_not_be_text(_coconut.matched_text((params,)))  #199 (line in Coconut source)
        if _coconut.isinstance(params, _coconut.abc.Sequence) and _coconut.len(params) >= 1 and _coconut.bool():  #199 (line in Coconut source)
            _coconut_case_item_0 = params[0]  # pyright: ignore[reportGeneralTypeIssues]  #199 (line in Coconut source)
            assert _coconut_case_item_0 == 0  #199 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.tuple(params)[1:]  #199 (line in Coconut source)
            return _changed(ChunkStyle(hyperlink=style.hyperlink), _coconut_case_rest_0)  #199 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((params,)))  #200 (line in Coconut source)
        _coconut_case_item_1 = params  #200 (line in Coconut source)
        if _coconut.bool():  #200 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #200 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 3  #200 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #200 (line in Coconut source)
            assert _coconut_case_item_2 == 5  #200 (line in Coconut source)
            _coconut_case_n_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #200 (line in Coconut source)
            c = _coconut_case_item_1[2]  # pyright: ignore[reportGeneralTypeIssues]  #200 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.tuple(_coconut_case_item_1)[3:]  #200 (line in Coconut source)
            if _coconut_case_n_0 in _LAYERS:  #200 (line in Coconut source)
                return _changed(  #200 (line in Coconut source)
                    style._replace(**{_LAYERS[_coconut_case_n_0]: Colour8Bit(c)}), _coconut_case_rest_1)  #201 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((params,)))  #203 (line in Coconut source)
        _coconut_case_item_3 = params  #203 (line in Coconut source)
        if _coconut.bool():  #203 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #203 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 5  #203 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
            assert _coconut_case_item_4 == 2  #203 (line in Coconut source)
            _coconut_case_n_1 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
            r = _coconut_case_item_3[2]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
            g = _coconut_case_item_3[3]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
            b = _coconut_case_item_3[4]  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.tuple(_coconut_case_item_3)[5:]  #203 (line in Coconut source)
            if _coconut_case_n_1 in _LAYERS:  #203 (line in Coconut source)
                return _changed(  #203 (line in Coconut source)
                    style._replace(**{_LAYERS[_coconut_case_n_1]: Colour24Bit(r, g, b)}), _coconut_case_rest_2)  #204 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((params,)))  #206 (line in Coconut source)
        _coconut_case_item_5 = params  #206 (line in Coconut source)
        if _coconut.bool():  #206 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #206 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) >= 1  #206 (line in Coconut source)
            _coconut_case_n_2 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #206 (line in Coconut source)
            _coconut_case_rest_3 = _coconut.tuple(_coconut_case_item_5)[1:]  #206 (line in Coconut source)
            if _coconut_case_n_2 in _COLOURS:  #206 (line in Coconut source)
                return _changed(  #206 (line in Coconut source)
                    style._replace(**{_COLOURS[_coconut_case_n_2][0]: _COLOURS[_coconut_case_n_2][1]}), _coconut_case_rest_3)  #207 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((params,)))  #209 (line in Coconut source)
        if _coconut.isinstance(params, _coconut.abc.Sequence) and _coconut.len(params) >= 1:  #209 (line in Coconut source)
            _coconut_case_n_3 = _coconut_sentinel  #209 (line in Coconut source)
            _coconut_case_rest_4 = _coconut.tuple(params)[1:]  #209 (line in Coconut source)
            return _changed(style._replace(**_SIMPLE.get(_coconut_case_n_3, {})), _coconut_case_rest_4)  #209 (line in Coconut source)


        raise _coconut.NotImplementedError  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('2 style, params', {"style": 'ChunkStyle', "params": 'T.Tuple[int, ...]', "return": 'ChunkStyle'})  #195 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)

        while True:  #195 (line in Coconut source)
            _coconut_match_check_4 = False  # type: _coconut.bool  #195 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
            if not _coconut_match_check_4:  #197 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #197 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_args[0]  #197 (line in Coconut source)
                    if _coconut_match_args[1] == ():  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_4 = True  #197 (line in Coconut source)
                if _coconut_match_check_4:  #197 (line in Coconut source)
                    style = _coconut_match_set_name_style  #197 (line in Coconut source)

                    return style  #197 (line in Coconut source)


            if not _coconut_match_check_4:  #199 (line in Coconut source)
                if not TYPE_CHECKING:  #199 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #199 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #199 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_args[0]  #199 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[1]  #199 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) >= 1) and (_coconut_match_temp_18[0] == 0):  #199 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut.tuple(_coconut_match_temp_18)[1:]  #199 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_19  #199 (line in Coconut source)
                            if not _coconut_match_kwargs:  #199 (line in Coconut source)
                                _coconut_match_check_4 = True  #199 (line in Coconut source)
                    if _coconut_match_check_4:  #199 (line in Coconut source)
                        style = _coconut_match_set_name_style  #199 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #199 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #199 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(style, (0,) + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #199 (line in Coconut source)

                        try:  #199 (line in Coconut source)
                            _coconut_tre_check_0 = _changed is _coconut_recursive_func_0  #199 (line in Coconut source)
                        except _coconut.NameError:  #199 (line in Coconut source)
                            _coconut_tre_check_0 = False  #199 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #199 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (ChunkStyle(hyperlink=style.hyperlink), rest,), {}  #199 (line in Coconut source)
                            continue  #199 (line in Coconut source)
                        else:  #199 (line in Coconut source)
                            return _coconut_tail_call_of(_changed)(ChunkStyle(hyperlink=style.hyperlink), rest)  #199 (line in Coconut source)


            if not _coconut_match_check_4:  #200 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 3:  #200 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #200 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_args[0]  #200 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[1]  #200 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) >= 3) and (_coconut_match_temp_20[1] == 5):  #200 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_20[0]  #200 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_20[2]  #200 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut.tuple(_coconut_match_temp_20)[3:]  #200 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_21  #200 (line in Coconut source)
                            if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                _coconut_match_check_4 = True  #200 (line in Coconut source)
                    if _coconut_match_check_4:  #200 (line in Coconut source)
                        style = _coconut_match_set_name_style  #200 (line in Coconut source)
                        n = _coconut_match_set_name_n  #200 (line in Coconut source)
                        c = _coconut_match_set_name_c  #200 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #200 (line in Coconut source)
                        if n in _LAYERS:  #200 (line in Coconut source)
                            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #200 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(style, (n, 5, c) + rest if n in _LAYERS)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)

                            try:  #200 (line in Coconut source)
                                _coconut_tre_check_0 = _changed is _coconut_recursive_func_0  #200 (line in Coconut source)
                            except _coconut.NameError:  #200 (line in Coconut source)
                                _coconut_tre_check_0 = False  #200 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #200 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (  #200 (line in Coconut source)
                                    style._replace(**{_LAYERS[n]: Colour8Bit(c)}), rest,), {}  #201 (line in Coconut source)
                                continue  #200 (line in Coconut source)
                            else:  #200 (line in Coconut source)
                                return _coconut_tail_call_of(_changed)(  #200 (line in Coconut source)
                                    style._replace(**{_LAYERS[n]: Colour8Bit(c)}), rest)  #201 (line in Coconut source)

                        else:  #200 (line in Coconut source)
                            _coconut_match_check_4 = False  #200 (line in Coconut source)
                            if not TYPE_CHECKING:  #200 (line in Coconut source)
                                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #200 (line in Coconut source)

            if not _coconut_match_check_4:  #203 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 5:  #203 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #203 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_args[0]  #203 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[1]  #203 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) >= 5) and (_coconut_match_temp_22[1] == 2):  #203 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_22[0]  #203 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_22[2]  #203 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_22[3]  #203 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_22[4]  #203 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut.tuple(_coconut_match_temp_22)[5:]  #203 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_23  #203 (line in Coconut source)
                            if not _coconut_match_kwargs:  #203 (line in Coconut source)
                                _coconut_match_check_4 = True  #203 (line in Coconut source)
                    if _coconut_match_check_4:  #203 (line in Coconut source)
                        style = _coconut_match_set_name_style  #203 (line in Coconut source)
                        n = _coconut_match_set_name_n  #203 (line in Coconut source)
                        r = _coconut_match_set_name_r  #203 (line in Coconut source)
                        g = _coconut_match_set_name_g  #203 (line in Coconut source)
                        b = _coconut_match_set_name_b  #203 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #203 (line in Coconut source)
                        if n in _LAYERS:  #203 (line in Coconut source)
                            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #203 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(style, (n, 2, r, g, b) + rest if n in _LAYERS)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)

                            try:  #203 (line in Coconut source)
                                _coconut_tre_check_0 = _changed is _coconut_recursive_func_0  #203 (line in Coconut source)
                            except _coconut.NameError:  #203 (line in Coconut source)
                                _coconut_tre_check_0 = False  #203 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #203 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (  #203 (line in Coconut source)
                                    style._replace(**{_LAYERS[n]: Colour24Bit(r, g, b)}), rest,), {}  #204 (line in Coconut source)
                                continue  #203 (line in Coconut source)
                            else:  #203 (line in Coconut source)
                                return _coconut_tail_call_of(_changed)(  #203 (line in Coconut source)
                                    style._replace(**{_LAYERS[n]: Colour24Bit(r, g, b)}), rest)  #204 (line in Coconut source)

                        else:  #203 (line in Coconut source)
                            _coconut_match_check_4 = False  #203 (line in Coconut source)
                            if not TYPE_CHECKING:  #203 (line in Coconut source)
                                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #203 (line in Coconut source)

            if not _coconut_match_check_4:  #206 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #206 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #206 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_args[0]  #206 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[1]  #206 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) >= 1):  #206 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_24[0]  #206 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut.tuple(_coconut_match_temp_24)[1:]  #206 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_25  #206 (line in Coconut source)
                            if not _coconut_match_kwargs:  #206 (line in Coconut source)
                                _coconut_match_check_4 = True  #206 (line in Coconut source)
                    if _coconut_match_check_4:  #206 (line in Coconut source)
                        style = _coconut_match_set_name_style  #206 (line in Coconut source)
                        n = _coconut_match_set_name_n  #206 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #206 (line in Coconut source)
                        if n in _COLOURS:  #206 (line in Coconut source)
                            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #206 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(style, (n,) + rest if n in _COLOURS)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)

                            try:  #206 (line in Coconut source)
                                _coconut_tre_check_0 = _changed is _coconut_recursive_func_0  #206 (line in Coconut source)
                            except _coconut.NameError:  #206 (line in Coconut source)
                                _coconut_tre_check_0 = False  #206 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #206 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (  #206 (line in Coconut source)
                                    style._replace(**{_COLOURS[n][0]: _COLOURS[n][1]}), rest,), {}  #207 (line in Coconut source)
                                continue  #206 (line in Coconut source)
                            else:  #206 (line in Coconut source)
                                return _coconut_tail_call_of(_changed)(  #206 (line in Coconut source)
                                    style._replace(**{_COLOURS[n][0]: _COLOURS[n][1]}), rest)  #207 (line in Coconut source)

                        else:  #206 (line in Coconut source)
                            _coconut_match_check_4 = False  #206 (line in Coconut source)
                            if not TYPE_CHECKING:  #206 (line in Coconut source)
                                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #206 (line in Coconut source)

            if not _coconut_match_check_4:  #209 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #209 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #209 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_args[0]  #209 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[1]  #209 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) >= 1):  #209 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_26[0]  #209 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.tuple(_coconut_match_temp_26)[1:]  #209 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_27  #209 (line in Coconut source)
                            if not _coconut_match_kwargs:  #209 (line in Coconut source)
                                _coconut_match_check_4 = True  #209 (line in Coconut source)
                    if _coconut_match_check_4:  #209 (line in Coconut source)
                        style = _coconut_match_set_name_style  #209 (line in Coconut source)
                        n = _coconut_match_set_name_n  #209 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #209 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #209 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(style, (n,) + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)

                        try:  #209 (line in Coconut source)
                            _coconut_tre_check_0 = _changed is _coconut_recursive_func_0  #209 (line in Coconut source)
                        except _coconut.NameError:  #209 (line in Coconut source)
                            _coconut_tre_check_0 = False  #209 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #209 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (style._replace(**_SIMPLE.get(n, {})), rest,), {}  #209 (line in Coconut source)
                            continue  #209 (line in Coconut source)
                        else:  #209 (line in Coconut source)
                            return _coconut_tail_call_of(_changed)(style._replace(**_SIMPLE.get(n, {})), rest)  #209 (line in Coconut source)




            if _coconut_match_check_4 is False:  #195 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _changed', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)
            return None  #195 (line in Coconut source)

    _coconut_recursive_func_0 = _changed  #195 (line in Coconut source)



__all__ = [  #212 (line in Coconut source)
    "AnsiToken",  #213 (line in Coconut source)
    "applySGRParams",  #214 (line in Coconut source)
    "CarriageReturn",  #215 (line in Coconut source)
    "OscCommand",  #216 (line in Coconut source)
    "OscHyperlink",  #217 (line in Coconut source)
    "OscOther",  #218 (line in Coconut source)
    "OscSequence",  #219 (line in Coconut source)
    "OtherCsiSequence",  #220 (line in Coconut source)
    "parseAnsiChunks",  #221 (line in Coconut source)
    "parseAnsiTokens",  #222 (line in Coconut source)
    "PlainText",  #223 (line in Coconut source)
    "SgrSequence",  #224 (line in Coconut source)
    "tokensToChunks"]  #225 (line in Coconut source)
