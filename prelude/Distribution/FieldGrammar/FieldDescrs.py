#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf5c136ec

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/FieldGrammar/FieldDescrs.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.FieldGrammar.FieldDescrs: a grammar's fields one at a time, by
their names.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Distribution.CabalSpecVersion import cabalSpecLatest  #8 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import FieldGrammar  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Boolean  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Constant  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _FreeText  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _FreeTextDef  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Hidden  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Known  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Monoidal  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Optional  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _OptionalDef  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Prefixed  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Record  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import _Unique  #9 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #24 (line in Coconut source)
from prelude.Distribution.Pretty import showFreeText  #25 (line in Coconut source)
from prelude.Text.Parsec import anyChar  #26 (line in Coconut source)
from prelude.Text.Parsec import many  #26 (line in Coconut source)
from prelude.Text.Parsec import spaces  #26 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #27 (line in Coconut source)
from prelude.Text.PrettyPrint import empty  #27 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #27 (line in Coconut source)
from prelude.base.classes import mappend  #28 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #29 (line in Coconut source)
from prelude.base.show import show  #30 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import maybe  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)


class _Descr(_coconut.NamedTuple("_Descr", [("printer", '_coconut.typing.Callable[[T.Any], Doc]'), ("parser", '_coconut.typing.Callable[[T.Any], ParsecParser[T.Any]]')])):  #34 (line in Coconut source)
    """
    How to show a field of a record, and how to read a record with a new one.
    """  #40 (line in Coconut source)


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('printer', 'parser')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        printer: _coconut.typing.Callable[[T.Any], Doc]  #34 (line in Coconut source)
        parser: _coconut.typing.Callable[[T.Any], ParsecParser[T.Any]]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (printer, parser,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('printer', 'parser'))  #34 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #43 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_FieldDescrs(_coconut.typing.Tuple['T.Mapping[str, _Descr]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __match_args__ = ('fields',)  #43 (line in Coconut source)
        def __new__(cls, fields: 'T.Mapping[str, _Descr]') -> 'FieldDescrs[_coconut.typing.Any]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def fields(self) -> 'T.Mapping[str, _Descr]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_FieldDescrs(_coconut.NamedTuple("FieldDescrs", [("fields", 'T.Mapping[str, _Descr]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class FieldDescrs(_coconut_data_fields_FieldDescrs[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
    """
    newtype FieldDescrs s a
    """  #46 (line in Coconut source)


    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('fields',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        fields: T.Mapping[str, _Descr]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fields,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fields',))  #43 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #49 (line in Coconut source)

def fieldDescrs(grammar: FieldGrammar[_coconut_typevar_A_1]) -> FieldDescrs[_coconut_typevar_A_1]:  #49 (line in Coconut source)
    """
    The fields of a grammar. (In Haskell, a grammar can just be used as this.)
    """  #52 (line in Coconut source)
    return FieldDescrs(frozendict(_described(grammar)))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldDescrs)  #49 (line in Coconut source)


def _reading(parser: ParsecParser[T.Any]) -> T.Any:  #56 (line in Coconut source)
    return lambda _old: parser  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading)  #56 (line in Coconut source)


_free_text: ParsecParser[str] = (_coconut_op_U2a_U3e)(spaces, many(anyChar).__fmap__(  #59 (line in Coconut source)
    lambda chars: _without_dots("".join(chars))))  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


def _without_dots(s: str) -> str:  #64 (line in Coconut source)
    return s if s == "." else "\n".join(  #65 (line in Coconut source)
        ["" if line.rstrip(" \t") == "." else line.strip() for line in s.splitlines()])  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_dots)  #64 (line in Coconut source)


def _inside(name: str, descr: _Descr) -> _Descr:  #70 (line in Coconut source)
    return _Descr(  #71 (line in Coconut source)
        lambda x: descr.printer(getattr(x, name)),  #72 (line in Coconut source)
        lambda x: descr.parser(getattr(x, name)).__fmap__(lambda new: x._replace(**{name: new})))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #70 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def _described(grammar: FieldGrammar[T.Any]) -> T.Dict[str, _Descr]:  #77 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _Record, '_Record', 3)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _Boolean, '_Boolean', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _Unique, '_Unique', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _OptionalDef, '_OptionalDef', 3)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _Optional, '_Optional', 2)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _Monoidal, '_Monoidal', 2)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _FreeText, '_FreeText', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, _FreeTextDef, '_FreeTextDef', 2)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, _Prefixed, '_Prefixed', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, _Known, '_Known', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, _Hidden, '_Hidden', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, _Constant, '_Constant', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        if _coconut.isinstance(grammar, _Record):  #79 (line in Coconut source)
            parts = _coconut.data_fields_tuple(_coconut.fields_of(_Record)(grammar))[2]  #79 (line in Coconut source)
            return {name: _inside(part_name, descr)  #80 (line in Coconut source)
                for part_name, part in parts  #81 (line in Coconut source)
                for name, descr in _described(part).items()}  #82 (line in Coconut source)
        if _coconut.isinstance(grammar, _Boolean):  #84 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(_Boolean)(grammar))[0]  #84 (line in Coconut source)
            return {_coconut_case_name_0: _Descr(lambda x: text(show(x)), _reading(parsec(bool)))}  #85 (line in Coconut source)
        if _coconut.isinstance(grammar, _Unique):  #87 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(_Unique)(grammar))[0]  #87 (line in Coconut source)
            _coconut_case_codec_0 = _coconut.data_fields_tuple(_coconut.fields_of(_Unique)(grammar))[1]  #87 (line in Coconut source)
            return {_coconut_case_name_1: _Descr(_coconut_partial(_coconut_case_codec_0.printer, cabalSpecLatest), _reading(_coconut_case_codec_0.parser))}  #88 (line in Coconut source)
        if _coconut.isinstance(grammar, _OptionalDef):  #90 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(_OptionalDef)(grammar))[0]  #90 (line in Coconut source)
            _coconut_case_codec_1 = _coconut.data_fields_tuple(_coconut.fields_of(_OptionalDef)(grammar))[1]  #90 (line in Coconut source)
            return {_coconut_case_name_2: _Descr(_coconut_partial(_coconut_case_codec_1.printer, cabalSpecLatest), _reading(_coconut_case_codec_1.parser))}  #91 (line in Coconut source)
        if _coconut.isinstance(grammar, _Optional):  #93 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(_Optional)(grammar))[0]  #93 (line in Coconut source)
            _coconut_case_codec_2 = _coconut.data_fields_tuple(_coconut.fields_of(_Optional)(grammar))[1]  #93 (line in Coconut source)
            return {_coconut_case_name_3: _Descr(  #94 (line in Coconut source)
                    _coconut_partial(maybe, empty, _coconut_partial(_coconut_case_codec_2.printer, cabalSpecLatest)),  #95 (line in Coconut source)
                    _reading(_coconut_case_codec_2.parser.__fmap__(Just)))}  #96 (line in Coconut source)
        if _coconut.isinstance(grammar, _Monoidal):  #99 (line in Coconut source)
            _coconut_case_name_4 = _coconut.data_fields_tuple(_coconut.fields_of(_Monoidal)(grammar))[0]  #99 (line in Coconut source)
            _coconut_case_codec_3 = _coconut.data_fields_tuple(_coconut.fields_of(_Monoidal)(grammar))[1]  #99 (line in Coconut source)
            return {_coconut_case_name_4: _Descr(  #100 (line in Coconut source)
                    _coconut_partial(_coconut_case_codec_3.printer, cabalSpecLatest),  #101 (line in Coconut source)
                    lambda old: _coconut_case_codec_3.parser.__fmap__(lambda new: mappend(old, new)))}  #102 (line in Coconut source)
        if _coconut.isinstance(grammar, _FreeText):  #105 (line in Coconut source)
            _coconut_case_name_5 = _coconut.data_fields_tuple(_coconut.fields_of(_FreeText)(grammar))[0]  #105 (line in Coconut source)
            return {_coconut_case_name_5: _Descr(_coconut_partial(maybe, empty, showFreeText), _reading(_free_text.__fmap__(Just)))}  #106 (line in Coconut source)
        if _coconut.isinstance(grammar, _FreeTextDef):  #108 (line in Coconut source)
            _coconut_case_name_6 = _coconut.data_fields_tuple(_coconut.fields_of(_FreeTextDef)(grammar))[0]  #108 (line in Coconut source)
            return {_coconut_case_name_6: _Descr(showFreeText, _reading(_free_text))}  #108 (line in Coconut source)
        if _coconut.isinstance(grammar, _Prefixed):  #109 (line in Coconut source)
            return {}  #109 (line in Coconut source)
        if _coconut.isinstance(grammar, _Known):  #110 (line in Coconut source)
            return {}  #110 (line in Coconut source)
        if _coconut.isinstance(grammar, _Hidden):  #111 (line in Coconut source)
            return {}  #111 (line in Coconut source)
        if _coconut.isinstance(grammar, _Constant):  #112 (line in Coconut source)
            return {}  #112 (line in Coconut source)
        return _described(T.cast(T.Any, grammar).grammar)  #113 (line in Coconut source)


else:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    @_coconut_match_params('0 grammar', {"grammar": 'FieldGrammar[T.Any]', "return": 'T.Dict[str, _Descr]'})  #77 (line in Coconut source)
    def _described(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Record if TYPE_CHECKING or _coconut_type(_Record) is _coconut_type else _coconut_checkable(_Record)):  #79 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, _Record, '_Record', 3)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_1[2]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #79 (line in Coconut source)
                        _coconut_match_check_0 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, _Record, '_Record', 3, ())  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #79 (line in Coconut source)

                return {name: _inside(part_name, descr)  #80 (line in Coconut source)
                    for part_name, part in parts  #81 (line in Coconut source)
                    for name, descr in _described(part).items()}  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Boolean if TYPE_CHECKING or _coconut_type(_Boolean) is _coconut_type else _coconut_checkable(_Boolean)):  #84 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, _Boolean, '_Boolean', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #84 (line in Coconut source)
                        _coconut_match_check_0 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, _Boolean, '_Boolean', 2, ())  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                name = _coconut_match_set_name_name  #84 (line in Coconut source)

                return {name: _Descr(lambda x: text(show(x)), _reading(parsec(bool)))}  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Unique if TYPE_CHECKING or _coconut_type(_Unique) is _coconut_type else _coconut_checkable(_Unique)):  #87 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, _Unique, '_Unique', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_5[1]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #87 (line in Coconut source)
                        _coconut_match_check_0 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, _Unique, '_Unique', 2, ())  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                name = _coconut_match_set_name_name  #87 (line in Coconut source)
                codec = _coconut_match_set_name_codec  #87 (line in Coconut source)

                return {name: _Descr(_coconut_partial(codec.printer, cabalSpecLatest), _reading(codec.parser))}  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _OptionalDef if TYPE_CHECKING or _coconut_type(_OptionalDef) is _coconut_type else _coconut_checkable(_OptionalDef)):  #90 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, _OptionalDef, '_OptionalDef', 3)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_7[1]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #90 (line in Coconut source)
                        _coconut_match_check_0 = None  #90 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, _OptionalDef, '_OptionalDef', 3, ())  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                name = _coconut_match_set_name_name  #90 (line in Coconut source)
                codec = _coconut_match_set_name_codec  #90 (line in Coconut source)

                return {name: _Descr(_coconut_partial(codec.printer, cabalSpecLatest), _reading(codec.parser))}  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _Optional if TYPE_CHECKING or _coconut_type(_Optional) is _coconut_type else _coconut_checkable(_Optional)):  #93 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, _Optional, '_Optional', 2)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_9[0]  #93 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_9[1]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #93 (line in Coconut source)
                        _coconut_match_check_0 = None  #93 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, _Optional, '_Optional', 2, ())  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                name = _coconut_match_set_name_name  #93 (line in Coconut source)
                codec = _coconut_match_set_name_codec  #93 (line in Coconut source)

                return {name: _Descr(  #94 (line in Coconut source)
                        _coconut_partial(maybe, empty, _coconut_partial(codec.printer, cabalSpecLatest)),  #95 (line in Coconut source)
                        _reading(codec.parser.__fmap__(Just)))}  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Monoidal if TYPE_CHECKING or _coconut_type(_Monoidal) is _coconut_type else _coconut_checkable(_Monoidal)):  #99 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, _Monoidal, '_Monoidal', 2)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[0]  #99 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_11[1]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #99 (line in Coconut source)
                        _coconut_match_check_0 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, _Monoidal, '_Monoidal', 2, ())  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                name = _coconut_match_set_name_name  #99 (line in Coconut source)
                codec = _coconut_match_set_name_codec  #99 (line in Coconut source)

                return {name: _Descr(  #100 (line in Coconut source)
                        _coconut_partial(codec.printer, cabalSpecLatest),  #101 (line in Coconut source)
                        lambda old: codec.parser.__fmap__(lambda new: mappend(old, new)))}  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _FreeText if TYPE_CHECKING or _coconut_type(_FreeText) is _coconut_type else _coconut_checkable(_FreeText)):  #105 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, _FreeText, '_FreeText', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_0 = True  #105 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #105 (line in Coconut source)
                        _coconut_match_check_0 = None  #105 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, _FreeText, '_FreeText', 1, ())  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                name = _coconut_match_set_name_name  #105 (line in Coconut source)

                return {name: _Descr(_coconut_partial(maybe, empty, showFreeText), _reading(_free_text.__fmap__(Just)))}  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _FreeTextDef if TYPE_CHECKING or _coconut_type(_FreeTextDef) is _coconut_type else _coconut_checkable(_FreeTextDef)):  #108 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, _FreeTextDef, '_FreeTextDef', 2)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #108 (line in Coconut source)
                        _coconut_match_check_0 = None  #108 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, _FreeTextDef, '_FreeTextDef', 2, ())  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                name = _coconut_match_set_name_name  #108 (line in Coconut source)

                return {name: _Descr(showFreeText, _reading(_free_text))}  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Prefixed if TYPE_CHECKING or _coconut_type(_Prefixed) is _coconut_type else _coconut_checkable(_Prefixed)):  #109 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, _Prefixed, '_Prefixed', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #109 (line in Coconut source)
                        _coconut_match_check_0 = None  #109 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, _Prefixed, '_Prefixed', 1, ())  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)

                return {}  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Known if TYPE_CHECKING or _coconut_type(_Known) is _coconut_type else _coconut_checkable(_Known)):  #110 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, _Known, '_Known', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #110 (line in Coconut source)
                        _coconut_match_check_0 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, _Known, '_Known', 1, ())  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)

                return {}  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, _Hidden if TYPE_CHECKING or _coconut_type(_Hidden) is _coconut_type else _coconut_checkable(_Hidden)):  #111 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, _Hidden, '_Hidden', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #111 (line in Coconut source)
                        _coconut_match_check_0 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, _Hidden, '_Hidden', 1, ())  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return {}  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, _Constant if TYPE_CHECKING or _coconut_type(_Constant) is _coconut_type else _coconut_checkable(_Constant)):  #112 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, _Constant, '_Constant', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #112 (line in Coconut source)
                        _coconut_match_check_0 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, _Constant, '_Constant', 1, ())  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)

                return {}  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("grammar" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("grammar")  #113 (line in Coconut source)
                _coconut_match_set_name_grammar = _coconut_match_temp_24  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                grammar = _coconut_match_set_name_grammar  #113 (line in Coconut source)

                return _coconut_tail_call_of(_described)(T.cast(T.Any, grammar).grammar)  #113 (line in Coconut source)



        if not _coconut_match_check_0:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _described', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #77 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def fieldDescrPretty(  #116 (line in Coconut source)
    descrs: FieldDescrs[_coconut_typevar_A_2],  #117 (line in Coconut source)
    name: str  #118 (line in Coconut source)
    ) -> Maybe[_coconut.typing.Callable[[_coconut_typevar_A_2], Doc]]:  #119 (line in Coconut source)
    """
    fieldDescrPretty :: FieldDescrs s a -> FieldName -> Maybe (s -> Doc)
    """  #122 (line in Coconut source)
    if name in descrs.fields:  #123 (line in Coconut source)
        return _coconut_tail_call_of(Just)(descrs.fields[name].printer)  #123 (line in Coconut source)
    return nothing  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldDescrPretty)  #116 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def fieldDescrParse(  #126 (line in Coconut source)
    descrs: FieldDescrs[_coconut_typevar_A_3],  #127 (line in Coconut source)
    name: str  #128 (line in Coconut source)
    ) -> Maybe[_coconut.typing.Callable[[_coconut_typevar_A_3], ParsecParser[_coconut_typevar_A_3]]]:  #129 (line in Coconut source)
    """
    fieldDescrParse :: CabalParsing m => FieldDescrs s a -> FieldName -> Maybe (s -> m s)
    """  #132 (line in Coconut source)
    if name in descrs.fields:  #133 (line in Coconut source)
        return _coconut_tail_call_of(Just)(descrs.fields[name].parser)  #133 (line in Coconut source)
    return nothing  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldDescrParse)  #126 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #136 (line in Coconut source)

def fieldDescrsToList(  #136 (line in Coconut source)
    descrs: FieldDescrs[_coconut_typevar_A_4]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Callable[[_coconut_typevar_A_4], Doc], _coconut.typing.Callable[[_coconut_typevar_A_4], ParsecParser[_coconut_typevar_A_4]]])]:  #137 (line in Coconut source)
    """
    fieldDescrsToList :: CabalParsing m => FieldDescrs s a -> [(FieldName, s -> Doc, s -> m s)]
    """  #141 (line in Coconut source)
    return [  #142 (line in Coconut source)
        (name, descr.printer, descr.parser)  #143 (line in Coconut source)
        for name, descr in sorted(descrs.fields.items(), key=_coconut.operator.itemgetter((0)))]  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldDescrsToList)  #136 (line in Coconut source)


__all__ = [  #148 (line in Coconut source)
    "fieldDescrParse",  #149 (line in Coconut source)
    "fieldDescrPretty",  #150 (line in Coconut source)
    "FieldDescrs",  #151 (line in Coconut source)
    "fieldDescrs",  #152 (line in Coconut source)
    "fieldDescrsToList"]  #153 (line in Coconut source)
