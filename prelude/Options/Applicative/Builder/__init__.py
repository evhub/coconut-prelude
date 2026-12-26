#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc3cdb4d8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Options/Applicative/Builder/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Options.Applicative.Builder: making parsers, and the modifiers for them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import mappend  #7 (line in Coconut source)
from prelude.base.classes import mconcat  #7 (line in Coconut source)
from prelude.base.classes import alt  #7 (line in Coconut source)
from prelude.base.classes import asTypeOf  #7 (line in Coconut source)
from prelude.base.show import show  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)
from prelude.Options.Applicative.Builder.Completer import listIOCompleter  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Options.Applicative.Builder.Completer import listCompleter  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Options.Applicative.Builder.Completer import bashCompleter  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Options.Applicative.Common import mapParserOptions  #15 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import Chunk  #16 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import paragraph  #16 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import Doc  #17 (line in Coconut source)
from prelude.Options.Applicative.Types import ParseError  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import InfoMsg  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import ExpectsArgError  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import ReadM  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import readerAsk  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import readerAbort  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import readerError  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import Completer  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import noCompleter  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import OptReader  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import OptionReader  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import FlagReader  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import ArgReader  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import CmdReader  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import Internal  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import Hidden  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import Visible  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import OptProperties  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import Option  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import Parser  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import Nil  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import Opt  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import Alt  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserInfo  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import NoIntersperse  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import AllPositionals  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import ForwardOptions  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserPrefs  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import NoBacktrack  #18 (line in Coconut source)
from prelude.Options.Applicative.Types import SubparserInline  #18 (line in Coconut source)
from prelude.Text.Read import readEither  #50 (line in Coconut source)


# Readers:


@_coconut_tco  #56 (line in Coconut source)
def _cannot_parse(s: str) -> ReadM[T.Any]:  #56 (line in Coconut source)
    return _coconut_tail_call_of(readerError)(f"cannot parse value `{s}'")  #56 (line in Coconut source)


#: str :: IsString s => ReadM s
#: -- the argument itself
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cannot_parse)  #56 (line in Coconut source)


str_: ReadM[str] = readerAsk  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def eitherReader(func: _coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]) -> ReadM[_coconut_typevar_A_0]:  #64 (line in Coconut source)
    """
    eitherReader :: (String -> Either String a) -> ReadM a
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(readerAsk.__bind__)(lambda s: (either)(readerError, ReadM.__pure__, func(s)))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherReader)  #64 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def maybeReader(func: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_1]]) -> ReadM[_coconut_typevar_A_1]:  #71 (line in Coconut source)
    """
    maybeReader :: (String -> Maybe a) -> ReadM a
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(readerAsk.__bind__)(lambda s: (maybe)(_cannot_parse(s), ReadM.__pure__, func(s)))  #75 (line in Coconut source)


#: auto :: Read a => ReadM a
#: -- the argument read as a Haskell literal (3, 2.5, "text", Just 1, ...)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeReader)  #71 (line in Coconut source)


auto: ReadM[T.Any] = maybeReader(lambda s: (either)(const(nothing), Just, readEither(s)))  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)

#: disabled :: ReadM a
disabled: ReadM[T.Any] = readerError("disabled option")  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


# Modifiers:


class Mod(_coconut.NamedTuple("Mod", [("names", 'T.Tuple[str, ...]'), ("commands", 'T.Tuple[(_coconut.typing.Tuple[str, ParserInfo]), ...]'), ("completer", 'Completer'), ("props", 'T.Mapping[str, T.Any]')])):  #89 (line in Coconut source)
    """
    Mod f a (and InfoMod a, PrefsMod)
    -- an option's names and properties, combined with <>: later ones win,
    --  except that names, commands, and completers accumulate
    """  #99 (line in Coconut source)

    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('names', 'commands', 'completer', 'props')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        names: T.Tuple[str, ...]  #89 (line in Coconut source)
        commands: T.Tuple[(_coconut.typing.Tuple[str, ParserInfo]), ...]  #89 (line in Coconut source)
        completer: Completer  #89 (line in Coconut source)
        props: T.Mapping[str, T.Any]  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (names, commands, completer, props,) = _coconut.data_field_getters(4)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    def __new__(cls,  #89 (line in Coconut source)
        names: T.Tuple[str, ...]=(),  #90 (line in Coconut source)
        commands: T.Tuple[(_coconut.typing.Tuple[str, ParserInfo]), ...]=(),  #91 (line in Coconut source)
        completer: Completer=noCompleter,  #92 (line in Coconut source)
        props: T.Mapping[str, T.Any]=_coconut_frozendict()):  #93 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (names, commands, completer, props))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #89 (line in Coconut source)
        _field_defaults = {"names": __new__.__defaults__[0], "commands": __new__.__defaults__[1], "completer": __new__.__defaults__[2], "props": __new__.__defaults__[3]}  #89 (line in Coconut source)

    def __mappend__(self, other: Mod) -> Mod:  #101 (line in Coconut source)
        return Mod(  #101 (line in Coconut source)
            self.names + other.names,  #102 (line in Coconut source)
            self.commands + other.commands,  #103 (line in Coconut source)
            (mappend)(self.completer, other.completer),  #104 (line in Coconut source)
            _coconut_frozendict({**self.props, **other.props}))  #105 (line in Coconut source)


    @staticmethod  #108 (line in Coconut source)
    def __mempty__() -> Mod:  #109 (line in Coconut source)
        return idm  #109 (line in Coconut source)


    #: idm :: Monoid m => m
    #: -- no modifiers

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('names', 'commands', 'completer', 'props'))  #109 (line in Coconut source)

idm: Mod = Mod()  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


def _prop(key: str, val: T.Any) -> Mod:  #117 (line in Coconut source)
    return Mod(props=_coconut_frozendict({key: val}))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prop)  #117 (line in Coconut source)


def long(name: str) -> Mod:  #120 (line in Coconut source)
    """
    long :: HasName f => String -> Mod f a
    """  #123 (line in Coconut source)
    return Mod((f"--{name}",))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(long)  #120 (line in Coconut source)


def short(name: str) -> Mod:  #127 (line in Coconut source)
    """
    short :: HasName f => Char -> Mod f a
    """  #130 (line in Coconut source)
    return Mod((f"-{name}",))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(short)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def metavar(name: str) -> Mod:  #134 (line in Coconut source)
    """
    metavar :: HasMetavar f => String -> Mod f a
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("propMetaVar", name)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metavar)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def help(text: str) -> Mod:  #141 (line in Coconut source)
    """
    help :: String -> Mod f a
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("propHelp", paragraph(text))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(help)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def helpDoc(doc: Maybe[Doc]) -> Mod:  #148 (line in Coconut source)
    """
    helpDoc :: Maybe Doc -> Mod f a
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("propHelp", Chunk(doc))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(helpDoc)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def value(default: T.Any) -> Mod:  #155 (line in Coconut source)
    """
    value :: HasValue f => a -> Mod f a
    -- the value when the option isn't given (which makes it optional)
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("default", default)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(value)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def showDefaultWith(shower: _coconut.typing.Callable[[T.Any], str]) -> Mod:  #163 (line in Coconut source)
    """
    showDefaultWith :: (a -> String) -> Mod f a
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("show_default", shower)  #167 (line in Coconut source)


#: showDefault :: Show a => Mod f a
#: -- shows the default in the help text, with show
if not TYPE_CHECKING: _coconut_lazy_annotate_def(showDefaultWith)  #163 (line in Coconut source)


showDefault: Mod = showDefaultWith(show)  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)

#: hidden :: Mod f a
#: -- leaves the option out of the usage line (but not the help text)
hidden: Mod = _prop("hidden", True)  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)

#: internal :: Mod f a
#: -- leaves the option out of the usage line and the help text
internal: Mod = _prop("internal", True)  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)

#: noGlobal :: Mod f a
#: -- leaves the option out of the global options of helpShowGlobals
noGlobal: Mod = _prop("propShowGlobal", False)  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def style(func: _coconut.typing.Callable[[Doc], Doc]) -> Mod:  #187 (line in Coconut source)
    """
    style :: (Doc -> Doc) -> Mod f a
    -- changes how the option looks in the help:
    --  style(annotate$(bold)), or style(const(pretty("..."))) to replace it
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("propDescMod", func)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(style)  #187 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def noArgError(err: ParseError) -> Mod:  #196 (line in Coconut source)
    """
    noArgError :: ParseError -> Mod OptionFields a
    -- the error when the option's argument is missing
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("no_arg_error", const(err))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noArgError)  #196 (line in Coconut source)


def command(name: str, parser_info: ParserInfo) -> Mod:  #204 (line in Coconut source)
    """
    command :: String -> ParserInfo a -> Mod CommandFields a
    """  #207 (line in Coconut source)
    return Mod(commands=((name, parser_info),))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def commandGroup(title: str) -> Mod:  #211 (line in Coconut source)
    """
    commandGroup :: String -> Mod CommandFields a
    -- the title over the commands in the help
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("group", title)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandGroup)  #211 (line in Coconut source)


def completer(c: Completer) -> Mod:  #219 (line in Coconut source)
    """
    completer :: HasCompleter f => Completer -> Mod f a
    """  #222 (line in Coconut source)
    return Mod(completer=c)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completer)  #219 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def completeWith(words: _coconut.typing.Iterable[str]) -> Mod:  #226 (line in Coconut source)
    """
    completeWith :: HasCompleter f => [String] -> Mod f a
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(completer)(listCompleter(words))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeWith)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def action(name: str) -> Mod:  #233 (line in Coconut source)
    """
    action :: HasCompleter f => String -> Mod f a
    -- completes with one of bash's actions, such as "file" or "directory"
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(completer)(bashCompleter(name))  #238 (line in Coconut source)


# Parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(action)  #233 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _parser(reader: OptReader, mod: Mod) -> Parser:  #244 (line in Coconut source)
    """An option with a modifier's properties, or else its default if it has one."""  #245 (line in Coconut source)
    _coconut_where_props_0 = mod.props  #247 (line in Coconut source)
    _coconut_where_opt_0 = Opt(  #248 (line in Coconut source)
        Option(  #249 (line in Coconut source)
            reader,  #250 (line in Coconut source)
            OptProperties(  #251 (line in Coconut source)
                propVisibility=Internal() if "internal" in _coconut_where_props_0 else Hidden() if "hidden" in _coconut_where_props_0 else Visible(),  #252 (line in Coconut source)
                propShowDefault=(  #253 (line in Coconut source)
                    _coconut_where_props_0["show_default"](_coconut_where_props_0["default"])  #254 (line in Coconut source)
                    if "show_default" in _coconut_where_props_0 and "default" in  #255 (line in Coconut source)
                    _coconut_where_props_0 else None),  #256 (line in Coconut source)
                **{key: val for key, val in _coconut_where_props_0.items() if key.startswith("prop")})))  #258 (line in Coconut source)


    if "default" in mod.props:  #246 (line in Coconut source)
        return _coconut_tail_call_of(Alt)(_coconut_where_opt_0, Nil(mod.props["default"]))  #246 (line in Coconut source)
    return _coconut_where_opt_0  #246 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parser)  #244 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def option(reader: ReadM[_coconut_typevar_A_2], mod: Mod=idm) -> Parser[_coconut_typevar_A_2]:  #264 (line in Coconut source)
    """
    option :: ReadM a -> Mod OptionFields a -> Parser a
    -- an option with an argument (--name ARG, --name=ARG, -n ARG, or -nARG)
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(_parser)(  #269 (line in Coconut source)
        OptionReader(  #270 (line in Coconut source)
            mod.names,  #271 (line in Coconut source)
            reader,  #272 (line in Coconut source)
            mod.completer,  #273 (line in Coconut source)
            mod.props.get("no_arg_error", ExpectsArgError)),  #274 (line in Coconut source)
        (mappend)(metavar("ARG"), mod))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #264 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def strOption(mod: Mod=idm) -> Parser[str]:  #280 (line in Coconut source)
    """
    strOption :: IsString s => Mod OptionFields s -> Parser s
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(option)(str_, mod)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strOption)  #280 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def flag(default: _coconut_typevar_A_3, active: _coconut_typevar_B_0, mod: Mod=idm) -> Parser[_coconut.typing.Union[_coconut_typevar_A_3, _coconut_typevar_B_0]]:  #287 (line in Coconut source)
    """
    flag :: a -> a -> Mod FlagFields a -> Parser a
    -- active if the flag is given, and default if not
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of((alt))(flag_(active, mod), Nil(default))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flag)  #287 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def flag_(active: _coconut_typevar_A_4, mod: Mod=idm) -> Parser[_coconut_typevar_A_4]:  #295 (line in Coconut source)
    """
    flag' :: a -> Mod FlagFields a -> Parser a
    -- a flag that has to be given (useful with <|>)
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(_parser)(FlagReader(mod.names, active), mod)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flag_)  #295 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def switch(mod: Mod=idm) -> Parser[bool]:  #303 (line in Coconut source)
    """
    switch :: Mod FlagFields Bool -> Parser Bool
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(flag)(False, True, mod)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switch)  #303 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #310 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def argument(reader: ReadM[_coconut_typevar_A_5], mod: Mod=idm) -> Parser[_coconut_typevar_A_5]:  #310 (line in Coconut source)
    """
    argument :: ReadM a -> Mod ArgumentFields a -> Parser a
    -- a positional argument
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(_parser)(ArgReader(reader, mod.completer), (mappend)(noGlobal, mod))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argument)  #310 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def strArgument(mod: Mod=idm) -> Parser[str]:  #318 (line in Coconut source)
    """
    strArgument :: IsString s => Mod ArgumentFields s -> Parser s
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(argument)(str_, mod)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strArgument)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def subparser(mod: Mod) -> Parser[T.Any]:  #325 (line in Coconut source)
    """
    subparser :: Mod CommandFields a -> Parser a
    -- a command, which parses the rest of the arguments with its own
    --  ParserInfo (give the commands with command(name, info(...)))
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(_parser)(  #331 (line in Coconut source)
        CmdReader(mod.props.get("group"), mod.commands), (mappend)(metavar("COMMAND"), mod))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subparser)  #325 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def abortOption(err: ParseError, mod: Mod=idm) -> Parser[_coconut.typing.Callable[[T.Any], T.Any]]:  #336 (line in Coconut source)
    """
    abortOption :: ParseError -> Mod OptionFields (a -> a) -> Parser (a -> a)
    -- an option that always fails with err
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(option)(readerAbort(err), mconcat([noArgError(err), value(ident), metavar(""), mod]))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abortOption)  #336 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def infoOption(text: str, mod: Mod=idm) -> Parser[_coconut.typing.Callable[[T.Any], T.Any]]:  #344 (line in Coconut source)
    """
    infoOption :: String -> Mod OptionFields (a -> a) -> Parser (a -> a)
    -- an option that prints text and exits (as --version does)
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(abortOption)(InfoMsg(text), mod)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infoOption)  #344 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #352 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def parserOptionGroup(title: str, p: Parser[_coconut_typevar_A_6]) -> Parser[_coconut_typevar_A_6]:  #352 (line in Coconut source)
    """
    parserOptionGroup :: String -> Parser a -> Parser a
    -- lists the options of p under a title of their own in the help (or for
    --  a group inside of another, under that one's)
    """  #357 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    def _coconut_where_grouped_0(o: Option) -> Option:  #359 (line in Coconut source)
        return _coconut_tail_call_of(o._replace)(  #360 (line in Coconut source)
            optProps=o.optProps._replace(propGroup=(title,) + o.optProps.propGroup))  #361 (line in Coconut source)


    # Programs:


    #: fullDesc :: InfoMod a
    #: -- shows the description and the option list in the help text (the default)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_grouped_0, None, lambda: {"Option": lambda: Option})  #359 (line in Coconut source)


    return _coconut_tail_call_of(mapParserOptions)(_coconut_where_grouped_0, p)  #358 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserOptionGroup)  #352 (line in Coconut source)


fullDesc: Mod = _prop("infoFullDesc", True)  #370 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #370 (line in Coconut source)

#: briefDesc :: InfoMod a
#: -- shows only the usage line in the help text
briefDesc: Mod = _prop("infoFullDesc", False)  #374 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #374 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def progDesc(text: str) -> Mod:  #377 (line in Coconut source)
    """
    progDesc :: String -> InfoMod a
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("infoProgDesc", paragraph(text))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(progDesc)  #377 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def progDescDoc(doc: Maybe[Doc]) -> Mod:  #384 (line in Coconut source)
    """
    progDescDoc :: Maybe Doc -> InfoMod a
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("infoProgDesc", Chunk(doc))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(progDescDoc)  #384 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def header(text: str) -> Mod:  #391 (line in Coconut source)
    """
    header :: String -> InfoMod a
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("infoHeader", paragraph(text))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #391 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def headerDoc(doc: Maybe[Doc]) -> Mod:  #398 (line in Coconut source)
    """
    headerDoc :: Maybe Doc -> InfoMod a
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("infoHeader", Chunk(doc))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerDoc)  #398 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def footer(text: str) -> Mod:  #405 (line in Coconut source)
    """
    footer :: String -> InfoMod a
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("infoFooter", paragraph(text))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footer)  #405 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def footerDoc(doc: Maybe[Doc]) -> Mod:  #412 (line in Coconut source)
    """
    footerDoc :: Maybe Doc -> InfoMod a
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("infoFooter", Chunk(doc))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footerDoc)  #412 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def failureCode(code: int) -> Mod:  #419 (line in Coconut source)
    """
    failureCode :: Int -> InfoMod a
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("infoFailureCode", code)  #423 (line in Coconut source)


#: noIntersperse :: InfoMod a
#: -- takes everything after the first positional argument as positional
if not TYPE_CHECKING: _coconut_lazy_annotate_def(failureCode)  #419 (line in Coconut source)


noIntersperse: Mod = _prop("infoPolicy", NoIntersperse())  #428 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #428 (line in Coconut source)

#: forwardOptions :: InfoMod a
#: -- takes options that there aren't as positional arguments (to pass them
#: --  on to another program)
forwardOptions: Mod = _prop("infoPolicy", ForwardOptions())  #433 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #433 (line in Coconut source)

#: allPositional :: InfoMod a
#: -- takes all arguments as positional
allPositional: Mod = _prop("infoPolicy", AllPositionals())  #437 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #437 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def info(parser: Parser[_coconut_typevar_A_7], mod: Mod=idm) -> ParserInfo[_coconut_typevar_A_7]:  #440 (line in Coconut source)
    """
    info :: Parser a -> InfoMod a -> ParserInfo a
    """  #443 (line in Coconut source)
    # (the parser could be just pure(x))
    return _coconut_tail_call_of(ParserInfo)((asTypeOf)(parser, Nil(None)), **mod.props)  #445 (line in Coconut source)


# Preferences:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(info)  #440 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def multiSuffix(suffix: str) -> Mod:  #451 (line in Coconut source)
    """
    multiSuffix :: String -> PrefsMod
    -- what to put after options that can be repeated, such as "..."
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("prefMultiSuffix", suffix)  #456 (line in Coconut source)


#: disambiguate :: PrefsMod
#: -- accepts the start of an option's or a command's name if it's the only
#: --  one that starts like that
if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiSuffix)  #451 (line in Coconut source)


disambiguate: Mod = _prop("prefDisambiguate", True)  #462 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #462 (line in Coconut source)

#: showHelpOnError :: PrefsMod
showHelpOnError: Mod = _prop("prefShowHelpOnError", True)  #465 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #465 (line in Coconut source)

#: showHelpOnEmpty :: PrefsMod
#: -- shows the help instead of what's missing if there are no arguments
showHelpOnEmpty: Mod = _prop("prefShowHelpOnEmpty", True)  #469 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #469 (line in Coconut source)

#: noBacktrack :: PrefsMod
#: -- doesn't go back to the options of a command's parent after it
noBacktrack: Mod = _prop("prefBacktrack", NoBacktrack())  #473 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #473 (line in Coconut source)

#: subparserInline :: PrefsMod
#: -- lets the options of a command and its parent be mixed
subparserInline: Mod = _prop("prefBacktrack", SubparserInline())  #477 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #477 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def columns(n: int) -> Mod:  #480 (line in Coconut source)
    """
    columns :: Int -> PrefsMod
    -- the width of the help text (80, if not given)
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("prefColumns", n)  #485 (line in Coconut source)


#: helpLongEquals :: PrefsMod
#: -- shows --name=ARG instead of --name ARG
if not TYPE_CHECKING: _coconut_lazy_annotate_def(columns)  #480 (line in Coconut source)


helpLongEquals: Mod = _prop("prefHelpLongEquals", True)  #490 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #490 (line in Coconut source)

#: helpShowGlobals :: PrefsMod
#: -- also lists the options of a command's parents in its help
helpShowGlobals: Mod = _prop("prefHelpShowGlobal", True)  #494 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #494 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def helpIndent(n: int) -> Mod:  #497 (line in Coconut source)
    """
    helpIndent :: Int -> PrefsMod
    -- the width of the column of options (24, if not given)
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("prefTabulateFill", n)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(helpIndent)  #497 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def briefHangPoint(n: int) -> Mod:  #505 (line in Coconut source)
    """
    briefHangPoint :: Int -> PrefsMod
    -- how long a program's name can be before the usage goes on the line after it
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("prefBriefHangPoint", n)  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(briefHangPoint)  #505 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def prefs(mod: Mod) -> ParserPrefs:  #513 (line in Coconut source)
    """
    prefs :: PrefsMod -> ParserPrefs
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(ParserPrefs)(**mod.props)  #517 (line in Coconut source)


#: defaultPrefs :: ParserPrefs
if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefs)  #513 (line in Coconut source)


defaultPrefs: ParserPrefs = prefs(idm)  #521 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #521 (line in Coconut source)


__all__ = [  #524 (line in Coconut source)
    "str_",  #525 (line in Coconut source)
    "auto",  #526 (line in Coconut source)
    "eitherReader",  #527 (line in Coconut source)
    "maybeReader",  #528 (line in Coconut source)
    "disabled",  #529 (line in Coconut source)
    "readerAbort",  #530 (line in Coconut source)
    "readerError",  #531 (line in Coconut source)
    "Mod",  #532 (line in Coconut source)
    "idm",  #533 (line in Coconut source)
    "long",  #534 (line in Coconut source)
    "short",  #535 (line in Coconut source)
    "metavar",  #536 (line in Coconut source)
    "help",  #537 (line in Coconut source)
    "helpDoc",  #538 (line in Coconut source)
    "value",  #539 (line in Coconut source)
    "showDefault",  #540 (line in Coconut source)
    "showDefaultWith",  #541 (line in Coconut source)
    "hidden",  #542 (line in Coconut source)
    "internal",  #543 (line in Coconut source)
    "noGlobal",  #544 (line in Coconut source)
    "style",  #545 (line in Coconut source)
    "noArgError",  #546 (line in Coconut source)
    "command",  #547 (line in Coconut source)
    "commandGroup",  #548 (line in Coconut source)
    "completer",  #549 (line in Coconut source)
    "completeWith",  #550 (line in Coconut source)
    "action",  #551 (line in Coconut source)
    "listIOCompleter",  #552 (line in Coconut source)
    "listCompleter",  #553 (line in Coconut source)
    "bashCompleter",  #554 (line in Coconut source)
    "option",  #555 (line in Coconut source)
    "strOption",  #556 (line in Coconut source)
    "flag",  #557 (line in Coconut source)
    "flag_",  #558 (line in Coconut source)
    "switch",  #559 (line in Coconut source)
    "argument",  #560 (line in Coconut source)
    "strArgument",  #561 (line in Coconut source)
    "subparser",  #562 (line in Coconut source)
    "abortOption",  #563 (line in Coconut source)
    "infoOption",  #564 (line in Coconut source)
    "parserOptionGroup",  #565 (line in Coconut source)
    "fullDesc",  #566 (line in Coconut source)
    "briefDesc",  #567 (line in Coconut source)
    "progDesc",  #568 (line in Coconut source)
    "progDescDoc",  #569 (line in Coconut source)
    "header",  #570 (line in Coconut source)
    "headerDoc",  #571 (line in Coconut source)
    "footer",  #572 (line in Coconut source)
    "footerDoc",  #573 (line in Coconut source)
    "failureCode",  #574 (line in Coconut source)
    "noIntersperse",  #575 (line in Coconut source)
    "forwardOptions",  #576 (line in Coconut source)
    "allPositional",  #577 (line in Coconut source)
    "info",  #578 (line in Coconut source)
    "multiSuffix",  #579 (line in Coconut source)
    "disambiguate",  #580 (line in Coconut source)
    "showHelpOnError",  #581 (line in Coconut source)
    "showHelpOnEmpty",  #582 (line in Coconut source)
    "noBacktrack",  #583 (line in Coconut source)
    "subparserInline",  #584 (line in Coconut source)
    "columns",  #585 (line in Coconut source)
    "helpLongEquals",  #586 (line in Coconut source)
    "helpShowGlobals",  #587 (line in Coconut source)
    "helpIndent",  #588 (line in Coconut source)
    "briefHangPoint",  #589 (line in Coconut source)
    "prefs",  #590 (line in Coconut source)
    "defaultPrefs"]  #591 (line in Coconut source)
