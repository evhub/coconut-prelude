#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc8d59149

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Dhall/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Dhall (the dhall package): values from Dhall, a language for configuration that
has types, functions, and imports, but where every program ends.

    data Server(host: str, port: int, tags: list[str])

    @do
    async def main():
        server = await inputFile(Server, "./server.dhall")
        greet = await input_(type str -> str, r'\\(name : Text) -> "Hello, ${name}!"')
        await putStrLn(greet(server.host))

The first argument says what the expression should be: a type, from whose
fields and constructors Dhall.Marshal finds how to decode it, or a Decoder. An
expression is parsed, its imports are loaded, its type is checked, and then its
normal form is decoded; whatever goes wrong first is raised (a ParseError, a
MissingImports, a TypeError_, or ExtractErrors).

Each of those steps has a module: Dhall.Parser, Dhall.Import, Dhall.TypeCheck,
Dhall.Eval, and Dhall.Marshal; and Dhall.Pretty, Dhall.Binary, Dhall.JSON, and
Dhall.Yaml write expressions in other ways.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import os as _os  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

from prelude.base.io import IO  #27 (line in Coconut source)
from prelude.base.io import unIO  #27 (line in Coconut source)
from prelude.Dhall.Core import throws  #28 (line in Coconut source)
from prelude.Dhall.Diff import diff  #29 (line in Coconut source)
from prelude.Dhall.Eval import normalize  #30 (line in Coconut source)
from prelude.Dhall.Import import assertNoImports  #31 (line in Coconut source)
from prelude.Dhall.Import import loadWith  #31 (line in Coconut source)
from prelude.Dhall.Import import statusAt  #31 (line in Coconut source)
from prelude.Dhall.Parser import exprFromText  #32 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  #33 (line in Coconut source)
from prelude.Dhall.Syntax import Let  #33 (line in Coconut source)
from prelude.Dhall.Syntax import Remote  #33 (line in Coconut source)
from prelude.Dhall.TypeCheck import typeOf  #34 (line in Coconut source)
from prelude.Dhall.TypeCheck import TypeError_  #34 (line in Coconut source)
from prelude.typevars import TypeForm  #35 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import accepts  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import auto  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import bool_  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import bounded  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import constructor  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import day  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import Decoder  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import defaultInterpretOptions  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import double  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import dynamic  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import extracted  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import extractError  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import ExtractError  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import ExtractErrors  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import ExtractionError  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import Extractor  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import field  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import function  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import genericAuto  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import genericAutoWith  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import int_  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import integer  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import InterpretOptions  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import InvalidDecoder  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import list_  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import localTime  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import map_  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import maybe_  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import natural  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import nonEmpty  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import pair  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import pairFromMapEntry  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import record  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import RecordDecoder  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import scientific  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import sequence  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import setFromDistinctList  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import setIgnoringDuplicates  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import SingletonConstructors  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import Bare  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import Wrapped  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import strictBytes  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import strictText  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import timeOfDay  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import timeZone  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import typeError  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import TypeMismatch  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import union_  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import UnionDecoder  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import unit  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import utcTime  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Decode import zonedTime  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import encodeConstructor  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import encodeConstructorWith  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import encodeField  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import encodeFieldWith  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import Encoder  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import genericToDhall  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import genericToDhallWith  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import inject  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import recordEncoder  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import RecordEncoder  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import unionEncoder  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import UnionEncoder  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import _coconut_op_U3e_U2a_U3c  # NOQA (re-exported)  #104 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import _coconut_op_U3e_U7c_U3c  # NOQA (re-exported)  #104 (line in Coconut source)


class InputSettings(_coconut.NamedTuple("InputSettings", [("rootDirectory", 'str'), ("sourceName", 'str'), ("substitutions", 'T.Mapping[str, Expr]'), ("useCache", 'bool'), ("imports", 'bool'), ("readRemote", '_coconut.typing.Optional[(_coconut.typing.Callable[[Remote, _coconut.typing.Sequence[((_coconut.typing.Tuple[str, str]))]], (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[str]])])]')])):  # type: ignore  #107 (line in Coconut source)
    """
    data InputSettings
    -- what imports are relative to, what the input is called in messages,
    --  variables that it can use, whether ~/.cache/dhall is used, whether it
    --  can import things, and how to get what's on the web (instead of with
    --  Network.HTTP.Client)
    """  #121 (line in Coconut source)


    #: defaultInputSettings :: InputSettings
    __slots__ = ()  # type: ignore  #107 (line in Coconut source)
    _coconut_is_data = True  # type: ignore  #107 (line in Coconut source)
    __match_args__ = ('rootDirectory', 'sourceName', 'substitutions', 'useCache', 'imports', 'readRemote')  # type: ignore  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # type: ignore  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # type: ignore  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # type: ignore  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # type: ignore  #107 (line in Coconut source)
    def __eq__(self, other):  # type: ignore  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # type: ignore  #107 (line in Coconut source)
    def __hash__(self):  # type: ignore  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # type: ignore  #107 (line in Coconut source)
    if not TYPE_CHECKING:  # type: ignore  #107 (line in Coconut source)
        rootDirectory: str  # type: ignore  #107 (line in Coconut source)
        sourceName: str  # type: ignore  #107 (line in Coconut source)
        substitutions: T.Mapping[str, Expr]  # type: ignore  #107 (line in Coconut source)
        useCache: bool  # type: ignore  #107 (line in Coconut source)
        imports: bool  # type: ignore  #107 (line in Coconut source)
        readRemote: _coconut.typing.Optional[(_coconut.typing.Callable[[Remote, _coconut.typing.Sequence[((_coconut.typing.Tuple[str, str]))]], (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[str]])])]  # type: ignore  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # type: ignore  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # type: ignore  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # type: ignore  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # type: ignore  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # type: ignore  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rootDirectory, sourceName, substitutions, useCache, imports, readRemote,) = _coconut.data_field_getters(6)  # type: ignore  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # type: ignore  #107 (line in Coconut source)
    def __new__(cls, rootDirectory: str=".", sourceName: str="(input)", substitutions: T.Mapping[str, Expr]={}, useCache: bool=True, imports: bool=True, readRemote: _coconut.typing.Optional[(_coconut.typing.Callable[[Remote, _coconut.typing.Sequence[((_coconut.typing.Tuple[str, str]))]], (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[str]])])]=None):  # type: ignore  #107 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rootDirectory, sourceName, substitutions, useCache, imports, readRemote))  # type: ignore  #107 (line in Coconut source)
    if not TYPE_CHECKING:  # type: ignore  #107 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  # type: ignore  #107 (line in Coconut source)
        _field_defaults = {"rootDirectory": __new__.__defaults__[0], "sourceName": __new__.__defaults__[1], "substitutions": __new__.__defaults__[2], "useCache": __new__.__defaults__[3], "imports": __new__.__defaults__[4], "readRemote": __new__.__defaults__[5]}  # type: ignore  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rootDirectory', 'sourceName', 'substitutions', 'useCache', 'imports', 'readRemote'))  # type: ignore  #107 (line in Coconut source)

defaultInputSettings = InputSettings()  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def parseWithSettings(settings: InputSettings, text: str) -> IO[Expr]:  #128 (line in Coconut source)
    """
    parseWithSettings :: MonadThrow m => InputSettings -> Text -> m (Expr Src Import)
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: throws(exprFromText(settings.sourceName, text)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseWithSettings)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def resolveWithSettings(settings: InputSettings, e: Expr) -> IO[Expr]:  #135 (line in Coconut source)
    """
    resolveWithSettings :: InputSettings -> Expr Src Import -> IO (Expr Src Void)
    -- loads its imports, and gives it the variables that the settings have
    """  #139 (line in Coconut source)
    _coconut_where_loaded_0 = (  #145 (line in Coconut source)
        loadWith(  #146 (line in Coconut source)
            statusAt(settings.rootDirectory, settings.useCache, settings.readRemote),  #147 (line in Coconut source)
            e)  #148 (line in Coconut source)
        if settings.imports  #150 (line in Coconut source)
        else assertNoImports(e))  #151 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_loaded_0.__fmap__)(lambda e: reduce(  #140 (line in Coconut source)
        lambda body, variable: Let(variable[0], None, variable[1], body),  #141 (line in Coconut source)
        reversed([*settings.substitutions.items(),]),  #142 (line in Coconut source)
        e))  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveWithSettings)  #135 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def typecheckWithSettings(settings: InputSettings, e: Expr) -> IO[Expr]:  #155 (line in Coconut source)
    """
    typecheckWithSettings :: MonadThrow m => InputSettings -> Expr Src Void -> m ()
    -- gives its type
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: throws(typeOf(e)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typecheckWithSettings)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def normalizeWithSettings(settings: InputSettings, e: Expr) -> Expr:  #163 (line in Coconut source)
    """
    normalizeWithSettings :: InputSettings -> Expr Src Void -> Expr Src Void
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(normalize)(e)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeWithSettings)  #163 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def input_(tp: _coconut.typing.Union[TypeForm[_coconut_typevar_A_0], Decoder[_coconut_typevar_A_0]], text: str) -> IO[_coconut_typevar_A_0]:  #170 (line in Coconut source)
    """
    input :: Decoder a -> Text -> IO a
    -- a value from an expression, which can import things

        >>> unIO(input_(int, "2 + 2"))
        4
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(inputWithSettings)(defaultInputSettings, tp, text)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(input_)  #170 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def inputWithSettings(  #181 (line in Coconut source)
    settings: InputSettings,  #182 (line in Coconut source)
    tp: _coconut.typing.Union[TypeForm[_coconut_typevar_A_1], Decoder[_coconut_typevar_A_1]],  #183 (line in Coconut source)
    text: str  #184 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #185 (line in Coconut source)
    """
    inputWithSettings :: InputSettings -> Decoder a -> Text -> IO a
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _interpreted(settings, tp, throws(exprFromText(settings.sourceName, text))))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputWithSettings)  #181 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def inputFile(tp: _coconut.typing.Union[TypeForm[_coconut_typevar_A_2], Decoder[_coconut_typevar_A_2]], path: str) -> IO[_coconut_typevar_A_2]:  #192 (line in Coconut source)
    """
    inputFile :: Decoder a -> FilePath -> IO a
    -- whose imports are relative to where it is
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(inputFileWithSettings)(defaultInputSettings, tp, path)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputFile)  #192 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def inputFileWithSettings(  #200 (line in Coconut source)
    settings: InputSettings,  #201 (line in Coconut source)
    tp: _coconut.typing.Union[TypeForm[_coconut_typevar_A_3], Decoder[_coconut_typevar_A_3]],  #202 (line in Coconut source)
    path: str  #203 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #204 (line in Coconut source)
    """
    inputFileWithSettings :: EvaluateSettings -> Decoder a -> FilePath -> IO a
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _interpreted(  #208 (line in Coconut source)
        settings._replace(rootDirectory=_os.path.dirname(path) or ".", sourceName=path),  #209 (line in Coconut source)
        tp,  #210 (line in Coconut source)
        throws(exprFromText(path, _read(path)))))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputFileWithSettings)  #200 (line in Coconut source)


def _read(path: str) -> str:  #215 (line in Coconut source)
    with open(path, encoding="utf-8", newline="") as file:  #216 (line in Coconut source)
        return file.read()  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #215 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def inputExpr(text: str) -> IO[Expr]:  #220 (line in Coconut source)
    """
    inputExpr :: Text -> IO (Expr Src Void)
    -- the normal form of an expression, whatever its type is
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(inputExprWithSettings)(defaultInputSettings, text)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputExpr)  #220 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def inputExprWithSettings(settings: InputSettings, text: str) -> IO[Expr]:  #228 (line in Coconut source)
    """
    inputExprWithSettings :: InputSettings -> Text -> IO (Expr Src Void)
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #232 (line in Coconut source)
        lambda: normalize(  #233 (line in Coconut source)
            _checked(settings, throws(exprFromText(settings.sourceName, text)))[0]))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputExprWithSettings)  #228 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def interpretExpr(e: Expr) -> IO[Expr]:  #239 (line in Coconut source)
    """
    interpretExpr :: Expr Src Import -> IO (Expr Src Void)
    -- inputExpr, for an expression that's been parsed
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(interpretExprWithSettings)(defaultInputSettings, e)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretExpr)  #239 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def interpretExprWithSettings(settings: InputSettings, e: Expr) -> IO[Expr]:  #247 (line in Coconut source)
    """
    interpretExprWithSettings :: InputSettings -> Expr Src Import -> IO (Expr Src Void)
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: normalize(_checked(settings, e)[0]))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretExprWithSettings)  #247 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def fromExpr(tp: _coconut.typing.Union[TypeForm[_coconut_typevar_A_4], Decoder[_coconut_typevar_A_4]], e: Expr) -> IO[_coconut_typevar_A_4]:  #254 (line in Coconut source)
    """
    fromExpr :: Decoder a -> Expr Src Import -> IO a
    -- input, for an expression that's been parsed
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(fromExprWithSettings)(defaultInputSettings, tp, e)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromExpr)  #254 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def fromExprWithSettings(  #262 (line in Coconut source)
    settings: InputSettings,  #263 (line in Coconut source)
    tp: _coconut.typing.Union[TypeForm[_coconut_typevar_A_5], Decoder[_coconut_typevar_A_5]],  #264 (line in Coconut source)
    e: Expr  #265 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_5]:  #266 (line in Coconut source)
    """
    fromExprWithSettings :: InputSettings -> Decoder a -> Expr Src Import -> IO a
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _interpreted(settings, tp, e))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromExprWithSettings)  #262 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def rawInput(tp: _coconut.typing.Union[TypeForm[_coconut_typevar_A_6], Decoder[_coconut_typevar_A_6]], e: Expr) -> _coconut_typevar_A_6:  #273 (line in Coconut source)
    """
    rawInput :: (Alternative f, FromDhall a) => Expr s Void -> f a
    -- a value from an expression without imports that's known to have the right
    --  type (or an ExtractErrors)
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(extracted)(_decoder(tp), normalize(e))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawInput)  #273 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def toDhall(tp: TypeForm[_coconut_typevar_A_7], x: _coconut_typevar_A_7) -> Expr:  #282 (line in Coconut source)
    """
    an expression for a value, given its type (embed inject, in Haskell), which
    Dhall.Pretty's pretty writes
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(inject(tp).embed)(x)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDhall)  #282 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def _decoder(tp: T.Any) -> Decoder[T.Any]:  #290 (line in Coconut source)
    if (isinstance)(tp, Decoder):  #290 (line in Coconut source)
        return tp  #290 (line in Coconut source)
    return _coconut_tail_call_of(auto)(tp)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoder)  #290 (line in Coconut source)


def _checked(settings: InputSettings, e: Expr) -> (_coconut.typing.Tuple[Expr, Expr]):  #293 (line in Coconut source)
    """An expression without its imports, and its type."""  #294 (line in Coconut source)
    resolved = unIO(resolveWithSettings(settings, e))  #295 (line in Coconut source)
    return (resolved, throws(typeOf(resolved)))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #293 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _interpreted(settings: InputSettings, tp: T.Any, e: Expr) -> T.Any:  #299 (line in Coconut source)
    decoder = _decoder(tp)  #300 (line in Coconut source)
    resolved, actual = _checked(settings, e)  #301 (line in Coconut source)
    if not accepts(decoder.expected, actual):  #302 (line in Coconut source)
        raise TypeError_(  #303 (line in Coconut source)
            resolved,  #304 (line in Coconut source)
            f"Expression doesn't match annotation\n\n{diff(decoder.expected, normalize(actual))}")  #305 (line in Coconut source)
    return _coconut_tail_call_of(extracted)(decoder, normalize(resolved))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interpreted)  #299 (line in Coconut source)


__all__ = [  #310 (line in Coconut source)
    "InputSettings",  #311 (line in Coconut source)
    "defaultInputSettings",  #312 (line in Coconut source)
    "parseWithSettings",  #313 (line in Coconut source)
    "resolveWithSettings",  #314 (line in Coconut source)
    "typecheckWithSettings",  #315 (line in Coconut source)
    "normalizeWithSettings",  #316 (line in Coconut source)
    "input_",  #317 (line in Coconut source)
    "inputWithSettings",  #318 (line in Coconut source)
    "inputFile",  #319 (line in Coconut source)
    "inputFileWithSettings",  #320 (line in Coconut source)
    "inputExpr",  #321 (line in Coconut source)
    "inputExprWithSettings",  #322 (line in Coconut source)
    "interpretExpr",  #323 (line in Coconut source)
    "interpretExprWithSettings",  #324 (line in Coconut source)
    "fromExpr",  #325 (line in Coconut source)
    "fromExprWithSettings",  #326 (line in Coconut source)
    "rawInput",  #327 (line in Coconut source)
    "toDhall",  #328 (line in Coconut source)
    "accepts",  #329 (line in Coconut source)
    "auto",  #330 (line in Coconut source)
    "bool_",  #331 (line in Coconut source)
    "bounded",  #332 (line in Coconut source)
    "constructor",  #333 (line in Coconut source)
    "day",  #334 (line in Coconut source)
    "Decoder",  #335 (line in Coconut source)
    "defaultInterpretOptions",  #336 (line in Coconut source)
    "double",  #337 (line in Coconut source)
    "dynamic",  #338 (line in Coconut source)
    "extracted",  #339 (line in Coconut source)
    "extractError",  #340 (line in Coconut source)
    "ExtractError",  #341 (line in Coconut source)
    "ExtractErrors",  #342 (line in Coconut source)
    "ExtractionError",  #343 (line in Coconut source)
    "Extractor",  #344 (line in Coconut source)
    "field",  #345 (line in Coconut source)
    "function",  #346 (line in Coconut source)
    "genericAuto",  #347 (line in Coconut source)
    "genericAutoWith",  #348 (line in Coconut source)
    "int_",  #349 (line in Coconut source)
    "integer",  #350 (line in Coconut source)
    "InterpretOptions",  #351 (line in Coconut source)
    "InvalidDecoder",  #352 (line in Coconut source)
    "list_",  #353 (line in Coconut source)
    "localTime",  #354 (line in Coconut source)
    "map_",  #355 (line in Coconut source)
    "maybe_",  #356 (line in Coconut source)
    "natural",  #357 (line in Coconut source)
    "nonEmpty",  #358 (line in Coconut source)
    "pair",  #359 (line in Coconut source)
    "pairFromMapEntry",  #360 (line in Coconut source)
    "record",  #361 (line in Coconut source)
    "RecordDecoder",  #362 (line in Coconut source)
    "scientific",  #363 (line in Coconut source)
    "sequence",  #364 (line in Coconut source)
    "setFromDistinctList",  #365 (line in Coconut source)
    "setIgnoringDuplicates",  #366 (line in Coconut source)
    "SingletonConstructors",  #367 (line in Coconut source)
    "Bare",  #368 (line in Coconut source)
    "Wrapped",  #369 (line in Coconut source)
    "strictBytes",  #370 (line in Coconut source)
    "strictText",  #371 (line in Coconut source)
    "timeOfDay",  #372 (line in Coconut source)
    "timeZone",  #373 (line in Coconut source)
    "typeError",  #374 (line in Coconut source)
    "TypeMismatch",  #375 (line in Coconut source)
    "union_",  #376 (line in Coconut source)
    "UnionDecoder",  #377 (line in Coconut source)
    "unit",  #378 (line in Coconut source)
    "utcTime",  #379 (line in Coconut source)
    "zonedTime",  #380 (line in Coconut source)
    "encodeConstructor",  #381 (line in Coconut source)
    "encodeConstructorWith",  #382 (line in Coconut source)
    "encodeField",  #383 (line in Coconut source)
    "encodeFieldWith",  #384 (line in Coconut source)
    "Encoder",  #385 (line in Coconut source)
    "genericToDhall",  #386 (line in Coconut source)
    "genericToDhallWith",  #387 (line in Coconut source)
    "inject",  #388 (line in Coconut source)
    "recordEncoder",  #389 (line in Coconut source)
    "RecordEncoder",  #390 (line in Coconut source)
    "unionEncoder",  #391 (line in Coconut source)
    "UnionEncoder", "_coconut_op_U3e_U2a_U3c", "_coconut_op_U3e_U7c_U3c"]  #392 (line in Coconut source)
