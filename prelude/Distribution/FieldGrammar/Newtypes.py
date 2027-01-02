#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbd21c30a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/FieldGrammar/Newtypes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.FieldGrammar.Newtypes: how the values of fields are read and
written, where it isn't the only way that their types have.

In Haskell, each of these is a newtype around what it reads. Here they're
Codecs, values with a parser and a printer:

    alaList(CommaVCat, Dependency)        # each on a line, with commas
    alaList(FSep, MQuoted(Extension))     # which can have quotes around them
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.Distribution.CabalSpecVersion import CabalSpecV1_12  #14 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV2_2  #14 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_0  #14 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecVersion  #14 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import cabalSpecFromVersionDigits  #14 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import showCabalSpecVersion  #14 (line in Coconut source)
from prelude.Distribution.Compiler import CompilerFlavor  #22 (line in Coconut source)
from prelude.Distribution.License import License  #23 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #24 (line in Coconut source)
from prelude.Distribution.Parsec import askCabalSpecVersion  #24 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #24 (line in Coconut source)
from prelude.Distribution.Parsec import lexemeParsec  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsecCommaList  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsecCommaNonEmpty  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsecLeadingCommaList  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsecLeadingCommaNonEmpty  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsecLeadingOptCommaList  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsecMaybeQuoted  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsecOptCommaList  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsecToken  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsecToken_  #24 (line in Coconut source)
from prelude.Distribution.Parsec import parsecWarning  #24 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTSpecVersion  #41 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #42 (line in Coconut source)
from prelude.Distribution.Pretty import prettyVersioned  #42 (line in Coconut source)
from prelude.Distribution.Pretty import showFilePath  #42 (line in Coconut source)
from prelude.Distribution.Pretty import showToken  #42 (line in Coconut source)
from prelude.Distribution.SPDX import AnyLicense  #48 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #49 (line in Coconut source)
from prelude.Distribution.Types.Version import mkVersion  #49 (line in Coconut source)
from prelude.Distribution.Types.Version import versionNumbers  #49 (line in Coconut source)
from prelude.Distribution.Types.VersionInterval import asVersionIntervals  #50 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import OrLaterVersion  #51 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import VersionRange  #51 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import anyVersion  #51 (line in Coconut source)
from prelude.Text.Parsec import many  #56 (line in Coconut source)
from prelude.Text.Parsec import many1  #56 (line in Coconut source)
from prelude.Text.Parsec import spaces  #56 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #56 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #57 (line in Coconut source)
from prelude.Text.PrettyPrint import comma  #57 (line in Coconut source)
from prelude.Text.PrettyPrint import fsep  #57 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #57 (line in Coconut source)
from prelude.Text.PrettyPrint import punctuate  #57 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #57 (line in Coconut source)
from prelude.Text.PrettyPrint import vcat  #57 (line in Coconut source)
from prelude.base.classes import pure  #66 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #67 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #67 (line in Coconut source)
from prelude.base.types import Either  #68 (line in Coconut source)
from prelude.base.types import Just  #68 (line in Coconut source)
from prelude.base.types import Left  #68 (line in Coconut source)
from prelude.base.types import Nothing  #68 (line in Coconut source)
from prelude.base.types import Right  #68 (line in Coconut source)
from prelude.base.types import either  #68 (line in Coconut source)

_NONE: T.Any = []  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #73 (line in Coconut source)
if TYPE_CHECKING:  #73 (line in Coconut source)
    class _coconut_data_fields_Codec(_coconut.typing.Tuple['ParsecParser[_coconut_typevar_A_0]', '_coconut.typing.Callable[[CabalSpecVersion, _coconut_typevar_A_0], Doc]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #73 (line in Coconut source)
        __match_args__ = ('parser', 'printer', 'empty')  #73 (line in Coconut source)
        def __new__(cls,  #73 (line in Coconut source)
            parser: 'ParsecParser[_coconut_typevar_A_0]',  #74 (line in Coconut source)
            printer: '_coconut.typing.Callable[[CabalSpecVersion, _coconut_typevar_A_0], Doc]',  #75 (line in Coconut source)
            empty: 'T.Any'):  #76 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def parser(self) -> 'ParsecParser[_coconut_typevar_A_0]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def printer(self) -> '_coconut.typing.Callable[[CabalSpecVersion, _coconut_typevar_A_0], Doc]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def empty(self) -> 'T.Any':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    class _coconut_data_fields_Codec(_coconut.NamedTuple("Codec", [("parser", 'ParsecParser[_coconut_typevar_A_0]'), ("printer", '_coconut.typing.Callable[[CabalSpecVersion, _coconut_typevar_A_0], Doc]'), ("empty", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #73 (line in Coconut source)
        __slots__ = ()  #73 (line in Coconut source)
class Codec(_coconut_data_fields_Codec[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #73 (line in Coconut source)
    """
    How a field's value is read and written. The printer is told the version
    of the format, and empty is the value of a field that isn't there, if it
    can be there several times.
    """  #82 (line in Coconut source)


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('parser', 'printer', 'empty')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        parser: ParsecParser[_coconut_typevar_A_0]  #73 (line in Coconut source)
        printer: _coconut.typing.Callable[[CabalSpecVersion, _coconut_typevar_A_0], Doc]  #73 (line in Coconut source)
        empty: T.Any  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parser, printer, empty,) = _coconut.data_field_getters(3)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    def __new__(cls,  #73 (line in Coconut source)
        parser: ParsecParser[_coconut_typevar_A_0],  #74 (line in Coconut source)
        printer: _coconut.typing.Callable[[CabalSpecVersion, _coconut_typevar_A_0], Doc],  #75 (line in Coconut source)
        empty: T.Any=_NONE):  #76 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (parser, printer, empty))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #73 (line in Coconut source)
        _field_defaults = {"empty": __new__.__defaults__[0]}  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parser', 'printer', 'empty'))  #73 (line in Coconut source)

def codecOf(tp: T.Any) -> Codec[T.Any]:  #85 (line in Coconut source)
    """
    A codec, or what a type with __parsec__ and __pretty__ methods has.
    """  #88 (line in Coconut source)
    return tp if (_coconut.isinstance)(tp, Codec) else Codec(parsec(tp), prettyVersioned)  #89 (line in Coconut source)


# Lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(codecOf)  #85 (line in Coconut source)


class Sep(_coconut.NamedTuple("Sep", [("prettySep", '_coconut.typing.Callable[[_coconut.typing.Sequence[Doc]], Doc]'), ("parseSep", '_coconut.typing.Callable[[ParsecParser[T.Any]], ParsecParser[T.List[T.Any]]]'), ("parseSepNE", '_coconut.typing.Callable[[ParsecParser[T.Any]], ParsecParser[T.List[T.Any]]]')])):  #95 (line in Coconut source)
    """
    class Sep sep where
        prettySep :: Proxy sep -> [Doc] -> Doc
        parseSep :: CabalParsing m => Proxy sep -> m a -> m [a]
        parseSepNE :: CabalParsing m => Proxy sep -> m a -> m (NonEmpty a)
    """  #105 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('prettySep', 'parseSep', 'parseSepNE')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        prettySep: _coconut.typing.Callable[[_coconut.typing.Sequence[Doc]], Doc]  #95 (line in Coconut source)
        parseSep: _coconut.typing.Callable[[ParsecParser[T.Any]], ParsecParser[T.List[T.Any]]]  #95 (line in Coconut source)
        parseSepNE: _coconut.typing.Callable[[ParsecParser[T.Any]], ParsecParser[T.List[T.Any]]]  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prettySep, parseSep, parseSepNE,) = _coconut.data_field_getters(3)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prettySep', 'parseSep', 'parseSepNE'))  #95 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def _since(  #108 (line in Coconut source)
    version: CabalSpecVersion,  #109 (line in Coconut source)
    new: T.Any,  #110 (line in Coconut source)
    old: T.Any,  #111 (line in Coconut source)
    p: ParsecParser[T.Any]  #112 (line in Coconut source)
    ) -> ParsecParser[T.List[T.Any]]:  #113 (line in Coconut source)
    return _coconut_tail_call_of((bind))(askCabalSpecVersion, (lambda v: new(p) if v >= version else old(p)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_since)  #108 (line in Coconut source)


_commas: T.Any = _coconut_partial(_since, CabalSpecV2_2(), parsecLeadingCommaList, parsecCommaList)  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)
_commas_1: T.Any = _coconut_partial(_since,  #118 (line in Coconut source)
    CabalSpecV2_2(), parsecLeadingCommaNonEmpty, parsecCommaNonEmpty)  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)
_optional_commas: T.Any = _coconut_partial(_since,  #121 (line in Coconut source)
    CabalSpecV3_0(), parsecLeadingOptCommaList, parsecOptCommaList)  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _spaced(p: ParsecParser[T.Any]) -> ParsecParser[T.Any]:  #126 (line in Coconut source)
    return _coconut_tail_call_of(many)((_coconut_op_U3c_U2a)(p, spaces))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spaced)  #126 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _spaced_1(p: ParsecParser[T.Any]) -> ParsecParser[T.Any]:  #129 (line in Coconut source)
    return _coconut_tail_call_of(many1)((_coconut_op_U3c_U2a)(p, spaces))  #129 (line in Coconut source)


#: data CommaVCat = CommaVCat
#: -- each on a line of its own, with commas
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spaced_1)  #129 (line in Coconut source)


CommaVCat = Sep(lambda docs: vcat(punctuate(comma, docs)), _commas, _commas_1)  #134 (line in Coconut source)

#: data CommaFSep = CommaFSep
#: -- as many on a line as there's room for, with commas
CommaFSep = Sep(lambda docs: fsep(punctuate(comma, docs)), _commas, _commas_1)  #138 (line in Coconut source)

#: data VCat = VCat
#: -- each on a line of its own; there can be commas
VCat = Sep(vcat, _optional_commas, _spaced_1)  #142 (line in Coconut source)

#: data FSep = FSep
#: -- as many on a line as there's room for; there can be commas
FSep = Sep(fsep, _optional_commas, _spaced_1)  #146 (line in Coconut source)

#: data NoCommaFSep = NoCommaFSep
NoCommaFSep = Sep(fsep, _spaced, _spaced_1)  #149 (line in Coconut source)


def _ala(  #152 (line in Coconut source)
    sep: Sep,  #153 (line in Coconut source)
    item: Codec[T.Any],  #154 (line in Coconut source)
    parser: ParsecParser[T.Any],  #155 (line in Coconut source)
    make: T.Any,  #156 (line in Coconut source)
    order: T.Any,  #157 (line in Coconut source)
    empty: T.Any  #158 (line in Coconut source)
    ) -> Codec[T.Any]:  #159 (line in Coconut source)
    return Codec(  #160 (line in Coconut source)
        parser.__fmap__(make),  #161 (line in Coconut source)
        lambda version, xs: sep.prettySep([item.printer(version, x) for x in order(xs)]),  #162 (line in Coconut source)
        empty)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ala)  #152 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def alaList(sep: Sep, item: T.Any) -> Codec[T.Any]:  #167 (line in Coconut source)
    """
    alaList :: sep -> [a] -> List sep (Identity a) a
    alaList' :: sep -> (a -> b) -> [a] -> List sep b a
    -- lists of a type's values, or of another codec's
    """  #172 (line in Coconut source)
    _coconut_where_codec_0 = codecOf(item)  #174 (line in Coconut source)


    return _coconut_tail_call_of(_ala)(sep, _coconut_where_codec_0, sep.parseSep(_coconut_where_codec_0.parser), list, list, _NONE)  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alaList)  #167 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def alaSet(sep: Sep, item: T.Any) -> Codec[T.Any]:  #177 (line in Coconut source)
    """
    alaSet :: sep -> Set a -> Set' sep (Identity a) a
    alaSet' :: sep -> (a -> b) -> Set a -> Set' sep b a
    """  #181 (line in Coconut source)
    _coconut_where_codec_1 = codecOf(item)  #183 (line in Coconut source)


    return _coconut_tail_call_of(_ala)(sep, _coconut_where_codec_1, sep.parseSep(_coconut_where_codec_1.parser), frozenset, sorted, _coconut.frozenset())  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alaSet)  #177 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def alaNonEmpty(sep: Sep, item: T.Any) -> Codec[T.Any]:  #186 (line in Coconut source)
    """
    alaNonEmpty :: sep -> NonEmpty a -> NonEmpty' sep (Identity a) a
    alaNonEmpty' :: sep -> (a -> b) -> NonEmpty a -> NonEmpty' sep b a
    -- lists that aren't empty
    """  #191 (line in Coconut source)
    _coconut_where_codec_2 = codecOf(item)  #193 (line in Coconut source)


    # Text and paths:

    #: newtype Token = Token { getToken :: String }
    #: -- a word, or anything in quotes
    return _coconut_tail_call_of(_ala)(sep, _coconut_where_codec_2, sep.parseSepNE(_coconut_where_codec_2.parser), list, list, _NONE)  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alaNonEmpty)  #186 (line in Coconut source)


Token: Codec[str] = Codec(parsecToken, lambda _version, s: showToken(s))  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #200 (line in Coconut source)

#: newtype Token' = Token' { getToken' :: String }
#: -- a word that can have commas in it, or anything in quotes
Token_: Codec[str] = Codec(parsecToken_, lambda _version, s: showToken(s))  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def MQuoted(item: T.Any) -> Codec[T.Any]:  #207 (line in Coconut source)
    """
    newtype MQuoted a = MQuoted { getMQuoted :: a }
    -- something that can have quotes around it
    """  #211 (line in Coconut source)
    _coconut_where_codec_3 = codecOf(item)  #213 (line in Coconut source)


    #: newtype FilePathNT = FilePathNT { getFilePathNT :: String }
    return _coconut_tail_call_of(_coconut_where_codec_3._replace)(parser=parsecMaybeQuoted(_coconut_where_codec_3.parser))  #212 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(MQuoted)  #207 (line in Coconut source)


FilePathNT: Codec[str] = Codec(  #217 (line in Coconut source)
    (bind)(parsecToken, (lambda token: pure(token) if token else unexpected("empty FilePath"))),  #218 (line in Coconut source)
    lambda _version, path: showFilePath(path))  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)

#: newtype SymbolicPathNT from to
SymbolicPathNT = FilePathNT  #223 (line in Coconut source)

#: newtype RelativePathNT from to
RelativePathNT = FilePathNT  #226 (line in Coconut source)

# The version of the format, and licenses:


@_coconut_tco  #231 (line in Coconut source)
def _from_range(versions: VersionRange) -> Version:  #231 (line in Coconut source)
    _coconut_where_intervals_0: T.Any = asVersionIntervals(versions)  #233 (line in Coconut source)


    if _coconut_where_intervals_0:  #232 (line in Coconut source)
        return _coconut_where_intervals_0[0].lower.version  #232 (line in Coconut source)
    return _coconut_tail_call_of(mkVersion)([0,])  #232 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_range)  #231 (line in Coconut source)


_range: ParsecParser[VersionRange] = (bind)(parsec(VersionRange),  #236 (line in Coconut source)
    (lambda versions: unexpected(  #237 (line in Coconut source)
        "cabal-version higher than 2.2 cannot be specified as a range. "  #238 (line in Coconut source)
        + "See https://github.com/haskell/cabal/issues/4899")  #239 (line in Coconut source)
    if _from_range(versions) >= mkVersion([2, 1])  #241 (line in Coconut source)
    else pure(versions)))  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #236 (line in Coconut source)


if TYPE_CHECKING:  #246 (line in Coconut source)
    def _advice(written: Either[Version, VersionRange], version: CabalSpecVersion, shown: str) -> _coconut.typing.Optional[str]:  #246 (line in Coconut source)
        """
    What's wrong with how the version is written, if anything is.
    """  #246 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #246 (line in Coconut source)
            if _coconut.isinstance(written, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(written, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #246 (line in Coconut source)
                pass  #246 (line in Coconut source)
            else:  #246 (line in Coconut source)
                _coconut.match_must_be_total(written)  #246 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #262 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        if _coconut.isinstance(written, Left):  #257 (line in Coconut source)
            if version < CabalSpecV1_12():  #257 (line in Coconut source)
                return ("With 1.10 or earlier, the 'cabal-version' field must use "  #258 (line in Coconut source)
                    + "range syntax rather than a simple version number. Use "  #259 (line in Coconut source)
                    + f"'cabal-version: >= {shown}'.")  #260 (line in Coconut source)
        if _coconut.isinstance(written, Left):  #262 (line in Coconut source)
            return None  #262 (line in Coconut source)
        if _coconut.isinstance(written, Right):  #263 (line in Coconut source)
            if version >= CabalSpecV1_12():  #263 (line in Coconut source)
                return ("Packages with 'cabal-version: 1.12' or later should specify a "  #264 (line in Coconut source)
                    + "specific version of the Cabal spec of the form "  #265 (line in Coconut source)
                    + f"'cabal-version: x.y'. Use 'cabal-version: {shown}'.")  #266 (line in Coconut source)
        if _coconut.isinstance(written, Right):  #268 (line in Coconut source)
            versions = _coconut.data_fields_tuple(_coconut.fields_of(Right)(written))[0]  #268 (line in Coconut source)
            if (isinstance)(versions, OrLaterVersion):  #268 (line in Coconut source)
                return None  #268 (line in Coconut source)
        if _coconut.isinstance(written, Right):  #269 (line in Coconut source)
            return ("It is recommended that the 'cabal-version' field only specify a "  #270 (line in Coconut source)
                + "version range of the form '>= x.y' for older cabal versions. Use "  #271 (line in Coconut source)
                + f"'cabal-version: >= {shown}'. "  #272 (line in Coconut source)
                + "Tools based on Cabal 1.10 and later will ignore upper bounds.")  #273 (line in Coconut source)


        raise _coconut.NotImplementedError  #246 (line in Coconut source)
else:  #246 (line in Coconut source)
    @_coconut_match_params('1 written, version, shown', {"written": 'Either[Version, VersionRange]', "version": 'CabalSpecVersion', "shown": 'str', "return": '_coconut.typing.Optional[str]'})  #246 (line in Coconut source)
    def _advice(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)
        """
    What's wrong with how the version is written, if anything is.
    """  #246 (line in Coconut source)


        _coconut_match_check_0 = False  # type: _coconut.bool  #246 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #246 (line in Coconut source)
        if not TYPE_CHECKING:  #246 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #246 (line in Coconut source)
        if not _coconut_match_check_0:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #257 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("version" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #257 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("version")  #257 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #257 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_temp_3  #257 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_4  #257 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_0 = True  #257 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #257 (line in Coconut source)
                        _coconut_match_check_0 = None  #257 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #257 (line in Coconut source)
            if _coconut_match_check_0:  #257 (line in Coconut source)
                version = _coconut_match_set_name_version  #257 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #257 (line in Coconut source)
                if version < CabalSpecV1_12():  #257 (line in Coconut source)

                    return ("With 1.10 or earlier, the 'cabal-version' field must use "  #258 (line in Coconut source)
                        + "range syntax rather than a simple version number. Use "  #259 (line in Coconut source)
                        + f"'cabal-version: >= {shown}'.")  #260 (line in Coconut source)
                else:  #257 (line in Coconut source)
                    _coconut_match_check_0 = False  #257 (line in Coconut source)

        if not _coconut_match_check_0:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 3:  #262 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #262 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_5 or _coconut.isinstance(_coconut_match_temp_5, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #262 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_5 else _coconut_match_temp_5  # type: _coconut_matched_fields  #262 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_0 = True  #262 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #262 (line in Coconut source)
                        _coconut_match_check_0 = None  #262 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Left, 'Left', 1, ())  #262 (line in Coconut source)
            if _coconut_match_check_0:  #262 (line in Coconut source)

                return None  #262 (line in Coconut source)

        if not _coconut_match_check_0:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("version" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("version")  #263 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #263 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_7, Right, 'Right', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_temp_8  #263 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_9  #263 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_0 = True  #263 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #263 (line in Coconut source)
                        _coconut_match_check_0 = None  #263 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Right, 'Right', 1, ())  #263 (line in Coconut source)
            if _coconut_match_check_0:  #263 (line in Coconut source)
                version = _coconut_match_set_name_version  #263 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #263 (line in Coconut source)
                if version >= CabalSpecV1_12():  #263 (line in Coconut source)

                    return ("Packages with 'cabal-version: 1.12' or later should specify a "  #264 (line in Coconut source)
                        + "specific version of the Cabal spec of the form "  #265 (line in Coconut source)
                        + f"'cabal-version: x.y'. Use 'cabal-version: {shown}'.")  #266 (line in Coconut source)
                else:  #263 (line in Coconut source)
                    _coconut_match_check_0 = False  #263 (line in Coconut source)

        if not _coconut_match_check_0:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 3:  #268 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #268 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_10 or _coconut.isinstance(_coconut_match_temp_10, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #268 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #268 (line in Coconut source)
                        _coconut_match_set_name_versions = _coconut_match_temp_11[0]  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_0 = True  #268 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #268 (line in Coconut source)
                        _coconut_match_check_0 = None  #268 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Right, 'Right', 1, ())  #268 (line in Coconut source)
            if _coconut_match_check_0:  #268 (line in Coconut source)
                versions = _coconut_match_set_name_versions  #268 (line in Coconut source)
                if (isinstance)(versions, OrLaterVersion):  #268 (line in Coconut source)

                    return None  #268 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut_match_check_0 = False  #268 (line in Coconut source)

        if not _coconut_match_check_0:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("shown" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("shown")  #269 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_12 or _coconut.isinstance(_coconut_match_temp_12, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #269 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_13  #269 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_0 = True  #269 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #269 (line in Coconut source)
                        _coconut_match_check_0 = None  #269 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, Right, 'Right', 1, ())  #269 (line in Coconut source)
            if _coconut_match_check_0:  #269 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #269 (line in Coconut source)

                return ("It is recommended that the 'cabal-version' field only specify a "  #270 (line in Coconut source)
                    + "version range of the form '>= x.y' for older cabal versions. Use "  #271 (line in Coconut source)
                    + f"'cabal-version: >= {shown}'. "  #272 (line in Coconut source)
                    + "Tools based on Cabal 1.10 and later will ignore upper bounds.")  #273 (line in Coconut source)



        if not _coconut_match_check_0:  #246 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _advice', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #246 (line in Coconut source)




@_coconut_tco  #277 (line in Coconut source)
def _spec_version(  #277 (line in Coconut source)
    written: Either[Version, VersionRange]  #278 (line in Coconut source)
    ) -> ParsecParser[CabalSpecVersion]:  #279 (line in Coconut source)
    version: Version = either(ident, _from_range, written)  #280 (line in Coconut source)
    _coconut_case_match_to_0 = cabalSpecFromVersionDigits(versionNumbers(version))  #281 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #282 (line in Coconut source)
    if TYPE_CHECKING:  #282 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #282 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #282 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #282 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #282 (line in Coconut source)
            _coconut_case_match_check_0 = True  #282 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #282 (line in Coconut source)
        return _coconut_tail_call_of(unexpected)(  #283 (line in Coconut source)
            f"Unknown cabal spec version specified: {prettyShow(version)}")  #284 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #286 (line in Coconut source)
        if TYPE_CHECKING:  #286 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #286 (line in Coconut source)
            _coconut_match_set_name_known = _coconut.unmatched  #286 (line in Coconut source)
            known = _coconut.unmatched  #286 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #286 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #286 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #286 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_16[0]  #286 (line in Coconut source)
                _coconut_case_match_check_0 = True  #286 (line in Coconut source)
        if _coconut_case_match_check_0:  #286 (line in Coconut source)
            known = _coconut_match_set_name_known  #286 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #286 (line in Coconut source)
            advice = _advice(written, known, prettyShow(version))  #287 (line in Coconut source)
            if advice is not None:  #290 (line in Coconut source)
                return _coconut_tail_call_of(parsecWarning(PWTSpecVersion(), advice).__fmap__)(const(known))  #289 (line in Coconut source)
            return _coconut_tail_call_of(pure)(known)  #291 (line in Coconut source)


    #: newtype SpecVersion = SpecVersion { getSpecVersion :: CabalSpecVersion }
    if _coconut_case_match_check_0 is False:  #281 (line in Coconut source)
        if TYPE_CHECKING:  #281 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #281 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #281 (line in Coconut source)
                _coconut.match_already_handled()  #281 (line in Coconut source)
            else:  #281 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #281 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #281 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spec_version)  #277 (line in Coconut source)


SpecVersion: Codec[CabalSpecVersion] = Codec(  #296 (line in Coconut source)
    (bind)(((_coconut_op_U3c_U7c_U3e)(parsec(Version).__fmap__(Left), _range.__fmap__(Right))), _spec_version),  #297 (line in Coconut source)
    lambda _version, x: text(  #298 (line in Coconut source)
        ("" if x >= CabalSpecV1_12() else ">=") + showCabalSpecVersion(x)))  #299 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #296 (line in Coconut source)

#: newtype SpecLicense = SpecLicense { getSpecLicense :: Either SPDX.License License }
SpecLicense: Codec[Either[AnyLicense, License]] = Codec(  #304 (line in Coconut source)
    (bind)(askCabalSpecVersion,  #305 (line in Coconut source)
        (lambda version: parsec(AnyLicense).__fmap__(Left)  #306 (line in Coconut source)
        if version >= CabalSpecV2_2()  #307 (line in Coconut source)
        else parsec(License).__fmap__(Right))),  #308 (line in Coconut source)
    lambda version, x: prettyVersioned(version, x.x))  #310 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #304 (line in Coconut source)

#: newtype TestedWith = TestedWith { getTestedWith :: (CompilerFlavor, VersionRange) }
TestedWith: Codec[(_coconut.typing.Tuple[CompilerFlavor, VersionRange])] = Codec(  #314 (line in Coconut source)
    (bind)  #315 (line in Coconut source)
    (  #314 (line in Coconut source)
    lexemeParsec(CompilerFlavor),  #315 (line in Coconut source)
        (lambda flavor: ((_coconut_op_U3c_U7c_U3e)(parsec(VersionRange), pure(anyVersion))).__fmap__(  #316 (line in Coconut source)
            lambda versions: (flavor, versions)))),  #317 (line in Coconut source)
    lambda version, x: (_coconut_op_U3c_U2b_U3e)(prettyVersioned(version, x[0]), prettyVersioned(version, x[1])))  #320 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #314 (line in Coconut source)


__all__ = [  #324 (line in Coconut source)
    "alaList",  #325 (line in Coconut source)
    "alaNonEmpty",  #326 (line in Coconut source)
    "alaSet",  #327 (line in Coconut source)
    "Codec",  #328 (line in Coconut source)
    "codecOf",  #329 (line in Coconut source)
    "CommaFSep",  #330 (line in Coconut source)
    "CommaVCat",  #331 (line in Coconut source)
    "FilePathNT",  #332 (line in Coconut source)
    "FSep",  #333 (line in Coconut source)
    "MQuoted",  #334 (line in Coconut source)
    "NoCommaFSep",  #335 (line in Coconut source)
    "RelativePathNT",  #336 (line in Coconut source)
    "Sep",  #337 (line in Coconut source)
    "SpecLicense",  #338 (line in Coconut source)
    "SpecVersion",  #339 (line in Coconut source)
    "SymbolicPathNT",  #340 (line in Coconut source)
    "TestedWith",  #341 (line in Coconut source)
    "Token",  #342 (line in Coconut source)
    "Token_",  #343 (line in Coconut source)
    "VCat"]  #344 (line in Coconut source)
