#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbf87fc18

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Toml/Codec/Error.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Codec.Error (the tomland package): what can go wrong in decoding.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



from prelude.Toml.Codec.BiMap import TomlBiMapError  #5 (line in Coconut source)
from prelude.Toml.Codec.BiMap import prettyBiMapError  #5 (line in Coconut source)
from prelude.Toml.Parser import TomlParseError  #6 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #7 (line in Coconut source)
from prelude.Toml.Type.Printer import pretty  #8 (line in Coconut source)
from prelude.Toml.Type.Printer import prettyKey  #8 (line in Coconut source)
from prelude.Toml.Type.TOML import TOML  #9 (line in Coconut source)


class _coconut_union_TomlDecodeError(_coconut.union_base):  #12 (line in Coconut source)
    """
    data TomlDecodeError = BiMapError Key TomlBiMapError | KeyNotFound Key | TableNotFound Key
        | TableArrayNotFound Key | ParseError TomlParseError | NotExactDecode TOML
    """  #16 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BiMapError], _coconut.typing.Type[KeyNotFound], _coconut.typing.Type[TableNotFound], _coconut.typing.Type[TableArrayNotFound], _coconut.typing.Type[ParseError], _coconut.typing.Type[NotExactDecode]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TomlDecodeError]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('BiMapError', 'KeyNotFound', 'TableNotFound', 'TableArrayNotFound', 'ParseError', 'NotExactDecode')  #12 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TomlDecodeError = _coconut.class_named(_coconut_py_str('TomlDecodeError'))(_coconut_union_TomlDecodeError)  #12 (line in Coconut source)
class BiMapError(_coconut_union_TomlDecodeError, _coconut.NamedTuple("BiMapError", [("key", 'Key'), ("error", 'TomlBiMapError')]), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('key', 'error')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        key: Key  #17 (line in Coconut source)
        error: TomlBiMapError  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, error,) = _coconut.data_field_getters(2)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'error'))  #17 (line in Coconut source)
class KeyNotFound(_coconut_union_TomlDecodeError, _coconut.NamedTuple("KeyNotFound", [("key", 'Key')]), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('key',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        key: Key  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #18 (line in Coconut source)
class TableNotFound(_coconut_union_TomlDecodeError, _coconut.NamedTuple("TableNotFound", [("key", 'Key')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('key',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        key: Key  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #19 (line in Coconut source)
class TableArrayNotFound(_coconut_union_TomlDecodeError, _coconut.NamedTuple("TableArrayNotFound", [("key", 'Key')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('key',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        key: Key  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #20 (line in Coconut source)
class ParseError(_coconut_union_TomlDecodeError, _coconut.NamedTuple("ParseError", [("error", 'TomlParseError')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('error',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        error: TomlParseError  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #21 (line in Coconut source)
class NotExactDecode(_coconut_union_TomlDecodeError, _coconut.NamedTuple("NotExactDecode", [("toml", 'TOML')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('toml',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        toml: TOML  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (toml,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('toml',))  #22 (line in Coconut source)


if TYPE_CHECKING:  #12 (line in Coconut source)
    TomlDecodeError: _coconut.typing.TypeAlias = BiMapError | KeyNotFound | TableNotFound | TableArrayNotFound | ParseError | NotExactDecode  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_TomlDecodeError.__union_variants__ = (BiMapError, KeyNotFound, TableNotFound, TableArrayNotFound, ParseError, NotExactDecode)  #12 (line in Coconut source)
    _coconut_union_TomlDecodeError.__union__ = _coconut_union_TomlDecodeError  #12 (line in Coconut source)
    TomlDecodeError = _coconut_union_TomlDecodeError  #12 (line in Coconut source)

def prettyTomlDecodeErrors(errors: _coconut.typing.Iterable[TomlDecodeError]) -> str:  #25 (line in Coconut source)
    """
    prettyTomlDecodeErrors :: [TomlDecodeError] -> Text
    """  #28 (line in Coconut source)
    _coconut_where_messages_0 = [prettyTomlDecodeError(e) for e in errors]  #32 (line in Coconut source)


    return "".join(  #29 (line in Coconut source)
        [line + "\n" for line in (f"tomland errors number: {len(_coconut_where_messages_0)}", *_coconut_where_messages_0)])  #30 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyTomlDecodeErrors)  #25 (line in Coconut source)


def prettyTomlDecodeError(e: TomlDecodeError) -> str:  #35 (line in Coconut source)
    """
    prettyTomlDecodeError :: TomlDecodeError -> Text
    """  #38 (line in Coconut source)
    return "tomland decode error:  " + _pretty(e)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyTomlDecodeError)  #35 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    def _pretty(e: TomlDecodeError) -> str:  #42 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #42 (line in Coconut source)
            if _coconut.isinstance(e, BiMapError) or _coconut.isinstance(e, KeyNotFound) or _coconut.isinstance(e, TableNotFound) or _coconut.isinstance(e, TableArrayNotFound) or _coconut.isinstance(e, NotExactDecode):  #42 (line in Coconut source)
                pass  #42 (line in Coconut source)
            elif _coconut.isinstance(e, ParseError):  #42 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = e[0]  #42 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(TomlParseError, 1)[0] or TomlParseError):  #42 (line in Coconut source)
                    pass  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #42 (line in Coconut source)
            else:  #42 (line in Coconut source)
                _coconut.match_must_be_total(e)  #42 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, TomlParseError, 'TomlParseError', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        if _coconut.isinstance(e, BiMapError):  #44 (line in Coconut source)
            _coconut_case_k_0 = e.key  #44 (line in Coconut source)
            _coconut_case_e_0 = e.error  #44 (line in Coconut source)
            return (f"BiMap error in key '{prettyKey(_coconut_case_k_0)}' : {prettyBiMapError(_coconut_case_e_0)}")  #45 (line in Coconut source)
        if _coconut.isinstance(e, KeyNotFound):  #47 (line in Coconut source)
            _coconut_case_k_1 = e.key  #47 (line in Coconut source)
            return f"Key {prettyKey(_coconut_case_k_1)} is not found"  #47 (line in Coconut source)
        if _coconut.isinstance(e, TableNotFound):  #48 (line in Coconut source)
            _coconut_case_k_2 = e.key  #48 (line in Coconut source)
            return f"Table [{prettyKey(_coconut_case_k_2)}] is not found"  #48 (line in Coconut source)
        if _coconut.isinstance(e, TableArrayNotFound):  #49 (line in Coconut source)
            _coconut_case_k_3 = e.key  #49 (line in Coconut source)
            return f"Table array [[{prettyKey(_coconut_case_k_3)}]] is not found"  #49 (line in Coconut source)
        if _coconut.isinstance(e, ParseError) and _coconut.isinstance(e.error, TomlParseError) and _coconut.bool():  #50 (line in Coconut source)
            message = _coconut.data_fields_tuple(_coconut.fields_of(TomlParseError)(e.error))[0]  #50 (line in Coconut source)
            return f"Parse error during conversion from TOML to custom user type:\n  {message}"  #51 (line in Coconut source)
        if _coconut.isinstance(e, NotExactDecode):  #52 (line in Coconut source)
            toml = e.toml  #52 (line in Coconut source)
            return (f"The following fields are present in TOML but not used:\n{pretty(toml)}")  #53 (line in Coconut source)


        raise _coconut.NotImplementedError  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'TomlDecodeError', "return": 'str'})  #42 (line in Coconut source)
    def _pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, BiMapError):  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is BiMapError and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, BiMapError, 'BiMapError', 2)  #44 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_1[1]  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                k = _coconut_match_set_name_k  #44 (line in Coconut source)
                e = _coconut_match_set_name_e  #44 (line in Coconut source)

                return (f"BiMap error in key '{prettyKey(k)}' : {prettyBiMapError(e)}")  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, KeyNotFound):  #47 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is KeyNotFound and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, KeyNotFound, 'KeyNotFound', 1)  #47 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #47 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_3[0]  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                k = _coconut_match_set_name_k  #47 (line in Coconut source)

                return f"Key {prettyKey(k)} is not found"  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, TableNotFound):  #48 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is TableNotFound and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, TableNotFound, 'TableNotFound', 1)  #48 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_5[0]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                k = _coconut_match_set_name_k  #48 (line in Coconut source)

                return f"Table [{prettyKey(k)}] is not found"  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, TableArrayNotFound):  #49 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is TableArrayNotFound and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, TableArrayNotFound, 'TableArrayNotFound', 1)  #49 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_7[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                k = _coconut_match_set_name_k  #49 (line in Coconut source)

                return f"Table array [[{prettyKey(k)}]] is not found"  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ParseError):  #50 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ParseError and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ParseError, 'ParseError', 1)  #50 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #50 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #50 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, TomlParseError if TYPE_CHECKING or _coconut_type(TomlParseError) is _coconut_type else _coconut_checkable(TomlParseError)):  #50 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, TomlParseError, 'TomlParseError', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #50 (line in Coconut source)
                                _coconut_match_set_name_message = _coconut_match_temp_11[0]  #50 (line in Coconut source)
                                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                    _coconut_match_check_0 = True  #50 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #50 (line in Coconut source)
                                _coconut_match_check_0 = None  #50 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_10, TomlParseError, 'TomlParseError', 1, ())  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                message = _coconut_match_set_name_message  #50 (line in Coconut source)

                return f"Parse error during conversion from TOML to custom user type:\n  {message}"  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, NotExactDecode):  #52 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is NotExactDecode and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, NotExactDecode, 'NotExactDecode', 1)  #52 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_toml = _coconut_match_temp_13[0]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #52 (line in Coconut source)

                return (f"The following fields are present in TOML but not used:\n{pretty(toml)}")  #53 (line in Coconut source)



        if not _coconut_match_check_0:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pretty', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #42 (line in Coconut source)




class LoadTomlException(Exception):  #57 (line in Coconut source)
    """
    data LoadTomlException = LoadTomlException FilePath Text
    -- raised by decodeFile
    """  #61 (line in Coconut source)
    def __str__(self) -> str:  #62 (line in Coconut source)
        return f"Couldnt parse file {self.args[0]}: {self.args[1]}"  #62 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #62 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #62 (line in Coconut source)

__all__ = [  #65 (line in Coconut source)
    "TomlDecodeError",  #66 (line in Coconut source)
    "prettyTomlDecodeErrors",  #67 (line in Coconut source)
    "prettyTomlDecodeError",  #68 (line in Coconut source)
    "LoadTomlException",  #69 (line in Coconut source)
    "BiMapError",  #70 (line in Coconut source)
    "KeyNotFound",  #71 (line in Coconut source)
    "TableNotFound",  #72 (line in Coconut source)
    "TableArrayNotFound",  #73 (line in Coconut source)
    "ParseError",  #74 (line in Coconut source)
    "NotExactDecode"]  #75 (line in Coconut source)
