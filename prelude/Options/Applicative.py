#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3eb8f48a

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../prelude-source/Options/Applicative.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Options.Applicative: command-line parsers built with Applicative and
Alternative (the optparse-applicative package):

    data Opts(name: str, count: int, verbose: bool)

    opts = liftA3(
        Opts,
        strOption(long("name") <> short("n") <> metavar("NAME") <> help("Who to greet")),
        option(auto, long("count") <> value(1) <> showDefault <> help("How many times")),
        switch(long("verbose") <> short("v")),
    )
    main = execParser(info(opts <**> helper, fullDesc <> progDesc("Greet someone")))

A Parser is a tree of options combined with <*>, <|>, many, some, and
optional. Running it takes the arguments one at a time: each option or
positional argument fills in the first leaf of the tree that accepts it,
and at the end the tree is evaluated, with defaults (value(...)) for the
leaves that weren't given. The same tree gives the usage line, the
--help text, and the "Missing:" error.

Readers (ReadM) turn an argument into a value: str_ (Haskell's str) keeps
it as a string, auto reads it as a Haskell literal (with the prelude's
read, so a number is just 3 but a string needs quotes), and eitherReader
or maybeReader wrap a function. Modifiers (Mod) combine with <>: long,
short, metavar, help, value, showDefault, hidden, internal, and command
(for subparser); info takes progDesc, header, footer, and failureCode, and
prefs takes showHelpOnError and showHelpOnEmpty.

Haskell's flag' is flag_, and str is str_.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import sys as _sys  #33 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    import typing as T  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    try:  #34 (line in Coconut source)
        T = _coconut.typing  #34 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #34 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #34 (line in Coconut source)

from prelude.base.classes import fmap  #36 (line in Coconut source)
from prelude.base.classes import Monadic  #36 (line in Coconut source)
from prelude.base.classes import asTypeOf  #36 (line in Coconut source)
from prelude.base.classes import ap  #36 (line in Coconut source)
from prelude.base.classes import alt  #36 (line in Coconut source)
from prelude.base.classes import mappend  #36 (line in Coconut source)
from prelude.base.classes import apFlipped  #36 (line in Coconut source)
from prelude.base.types import Maybe  #37 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.base.types import Nothing  #37 (line in Coconut source)
from prelude.base.types import nothing  #37 (line in Coconut source)
from prelude.base.types import maybe  #37 (line in Coconut source)
from prelude.base.types import Either  #37 (line in Coconut source)
from prelude.base.types import Left  #37 (line in Coconut source)
from prelude.base.types import Right  #37 (line in Coconut source)
from prelude.base.types import either  #37 (line in Coconut source)
from prelude.base.show import show  #38 (line in Coconut source)
from prelude.base.io import IO  #39 (line in Coconut source)
from prelude.base.io import unIO  #39 (line in Coconut source)
from prelude.Control.Applicative import many  # NOQA (re-exported, as Options.Applicative does)  #40 (line in Coconut source)
from prelude.Control.Applicative import some  # NOQA (re-exported, as Options.Applicative does)  #40 (line in Coconut source)
from prelude.Control.Applicative import optional  # NOQA (re-exported, as Options.Applicative does)  #40 (line in Coconut source)
from prelude.Text.Read import readEither  #41 (line in Coconut source)
from prelude.System.Exit import exitWith  #42 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #42 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #42 (line in Coconut source)
from prelude.System.Exit import ExitCode  #42 (line in Coconut source)
from prelude.System.Environment import getArgs  #43 (line in Coconut source)
from prelude.System.Environment import getProgName  #43 (line in Coconut source)


# Readers:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #57 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_ReadM(_coconut.typing.Tuple['_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __match_args__ = ('run',)  #49 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_ReadM(_coconut.typing.NamedTuple("ReadM", [("run", '_coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class ReadM(_coconut_data_fields_ReadM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
    """
    newtype ReadM a
    -- turns an argument into a value: run(s) is Right(value) or Left(error)
    """  #53 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('run',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        run: _coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_0]]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    @_coconut_tco  #55 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> ReadM[_coconut_typevar_B_0]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(ReadM)(lambda s: fmap(func, self.run(s)))  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ReadM[_coconut_typevar_B_1]]) -> ReadM[_coconut_typevar_B_1]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(ReadM)(lambda s: (either)(Left, lambda x: func(x).run(s), self.run(s)))  #57 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def __pure__(x: T.Any) -> ReadM:  #62 (line in Coconut source)
        return _coconut_tail_call_of(ReadM)(lambda _: Right(x))  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __fail__(msg: str) -> ReadM:  #65 (line in Coconut source)
        return _coconut_tail_call_of(readerError)(msg)  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #65 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def _cannot_parse(s: str) -> Either:  #68 (line in Coconut source)
    return _coconut_tail_call_of(Left)("cannot parse value `{_coconut_format_0}'".format(_coconut_format_0=(s)))  #68 (line in Coconut source)


#: str :: IsString s => ReadM s
#: -- the argument itself
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cannot_parse)  #68 (line in Coconut source)


str_: ReadM[str] = ReadM(Right)  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)

#: auto :: Read a => ReadM a
#: -- the argument read as a Haskell literal (3, 2.5, "text", Just 1, ...)
auto: ReadM[T.Any] = ReadM(lambda s: (either)(lambda _: _cannot_parse(s), Right, readEither(s)))  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def eitherReader(func: _coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_1]]) -> ReadM[_coconut_typevar_A_1]:  #80 (line in Coconut source)
    """
    eitherReader :: (String -> Either String a) -> ReadM a
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(ReadM)(func)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherReader)  #80 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def maybeReader(func: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_2]]) -> ReadM[_coconut_typevar_A_2]:  #87 (line in Coconut source)
    """
    maybeReader :: (String -> Maybe a) -> ReadM a
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(ReadM)(lambda s: (maybe)(_cannot_parse(s), Right, func(s)))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeReader)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def readerError(msg: str) -> ReadM[T.Any]:  #94 (line in Coconut source)
    """
    readerError :: String -> ReadM a
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(ReadM)(lambda _: Left(msg))  #98 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readerError)  #94 (line in Coconut source)


class Mod(_coconut.typing.NamedTuple("Mod", [("names", 'T.Tuple[str, ...]'), ("props", 'T.Mapping[str, T.Any]')])):  #104 (line in Coconut source)
    """
    Mod f a (and InfoMod a, PrefsMod)
    -- an option's names and properties, combined with <>: later ones win,
    --  except that names and commands accumulate
    """  #109 (line in Coconut source)

    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('names', 'props')  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        names: T.Tuple[str, ...]  #104 (line in Coconut source)
        props: T.Mapping[str, T.Any]  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (names, props,) = _coconut.data_field_getters(2)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)

    @_coconut_tco  #111 (line in Coconut source)
    def __mappend__(self, other: Mod) -> Mod:  #111 (line in Coconut source)
        return _coconut_tail_call_of(Mod)(self.names + other.names, _coconut_frozendict({**self.props, **other.props, "commands": self.props.get("commands", ()) + other.props.get("commands", ())}))  #112 (line in Coconut source)


    @staticmethod  #121 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def __mempty__() -> Mod:  #122 (line in Coconut source)
        return _coconut_tail_call_of(Mod)((), _coconut_frozendict())  #122 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('names', 'props'))  #122 (line in Coconut source)

_no_mod: Mod = Mod((), _coconut_frozendict())  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _prop(key: str, val: T.Any) -> Mod:  #128 (line in Coconut source)
    return _coconut_tail_call_of(Mod)((), _coconut_frozendict({key: val}))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prop)  #128 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def long(name: str) -> Mod:  #131 (line in Coconut source)
    """
    long :: HasName f => String -> Mod f a
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(Mod)(("--{_coconut_format_0}".format(_coconut_format_0=(name)),), _coconut_frozendict())  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(long)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def short(name: str) -> Mod:  #138 (line in Coconut source)
    """
    short :: HasName f => Char -> Mod f a
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(Mod)(("-{_coconut_format_0}".format(_coconut_format_0=(name)),), _coconut_frozendict())  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(short)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def metavar(name: str) -> Mod:  #145 (line in Coconut source)
    """
    metavar :: HasMetavar f => String -> Mod f a
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("metavar", name)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metavar)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def help(text: str) -> Mod:  #152 (line in Coconut source)
    """
    help :: String -> Mod f a
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("help", text)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(help)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def value(default: T.Any) -> Mod:  #159 (line in Coconut source)
    """
    value :: HasValue f => a -> Mod f a
    -- the value when the option isn't given (which makes it optional)
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("value", default)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(value)  #159 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def showDefaultWith(shower: _coconut.typing.Callable[[T.Any], str]) -> Mod:  #167 (line in Coconut source)
    """
    showDefaultWith :: (a -> String) -> Mod f a
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("show_default", shower)  #171 (line in Coconut source)


#: showDefault :: Show a => Mod f a
#: -- shows the default in the help text, with show
if not TYPE_CHECKING: _coconut_lazy_annotate_def(showDefaultWith)  #167 (line in Coconut source)


showDefault: Mod = showDefaultWith(show)  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)

#: hidden :: Mod f a
#: -- leaves the option out of the usage line (but not the help text)
hidden: Mod = _prop("hidden", True)  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)

#: internal :: Mod f a
#: -- leaves the option out of the usage line and the help text
internal: Mod = (mappend)(_prop("internal", True), hidden)  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def command(name: str, parser_info: ParserInfo) -> Mod:  #187 (line in Coconut source)
    """
    command :: String -> ParserInfo a -> Mod CommandFields a
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("commands", ((name, parser_info),))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def progDesc(text: str) -> Mod:  #194 (line in Coconut source)
    """
    progDesc :: String -> InfoMod a
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("progDesc", text)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(progDesc)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def header(text: str) -> Mod:  #201 (line in Coconut source)
    """
    header :: String -> InfoMod a
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("header", text)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def footer(text: str) -> Mod:  #208 (line in Coconut source)
    """
    footer :: String -> InfoMod a
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("footer", text)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footer)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def failureCode(code: int) -> Mod:  #215 (line in Coconut source)
    """
    failureCode :: Int -> InfoMod a
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_prop)("failureCode", code)  #219 (line in Coconut source)


#: fullDesc :: InfoMod a
#: -- shows the description and the option list in the help text (the default)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(failureCode)  #215 (line in Coconut source)


fullDesc: Mod = _prop("brief", False)  #224 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)

#: briefDesc :: InfoMod a
#: -- shows only the usage line in the help text
briefDesc: Mod = _prop("brief", True)  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)

#: showHelpOnError :: PrefsMod
showHelpOnError: Mod = _prop("showHelpOnError", True)  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)

#: showHelpOnEmpty :: PrefsMod
showHelpOnEmpty: Mod = _prop("showHelpOnEmpty", True)  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)


# Parsers:


class _coconut_union__Reader(_coconut.union_base):  #240 (line in Coconut source)
    """What an option does with its argument."""  #241 (line in Coconut source)
    __slots__ = ()  #240 (line in Coconut source)
    if TYPE_CHECKING:  #240 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_OptionR], _coconut.typing.Type[_FlagR], _coconut.typing.Type[_ArgR], _coconut.typing.Type[_CmdR], _coconut.typing.Type[_AbortR]], ...]]'  #240 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Reader]]'  #240 (line in Coconut source)
    else:  #240 (line in Coconut source)
        _coconut_union_variants = ('_OptionR', '_FlagR', '_ArgR', '_CmdR', '_AbortR')  #240 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Reader'))(_coconut_union__Reader)  #240 (line in Coconut source)
class _OptionR(_coconut_union__Reader, _coconut.typing.NamedTuple("_OptionR", [("read", 'ReadM')]), _coconut.union_variant):  #242 (line in Coconut source)
    __slots__ = ()  #242 (line in Coconut source)
    _coconut_is_data = True  #242 (line in Coconut source)
    __match_args__ = ('read',)  #242 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #242 (line in Coconut source)
    def __eq__(self, other):  #242 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #242 (line in Coconut source)
    def __hash__(self):  #242 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        read: ReadM  #242 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #242 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #242 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #242 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #242 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #242 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (read,) = _coconut.data_field_getters(1)  #242 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #242 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('read',))  #242 (line in Coconut source)
class _FlagR(_coconut_union__Reader, _coconut.typing.NamedTuple("_FlagR", [("active", 'T.Any')]), _coconut.union_variant):  #243 (line in Coconut source)
    __slots__ = ()  #243 (line in Coconut source)
    _coconut_is_data = True  #243 (line in Coconut source)
    __match_args__ = ('active',)  #243 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #243 (line in Coconut source)
    def __eq__(self, other):  #243 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #243 (line in Coconut source)
    def __hash__(self):  #243 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #243 (line in Coconut source)
    if not TYPE_CHECKING:  #243 (line in Coconut source)
        active: T.Any  #243 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #243 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #243 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #243 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #243 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #243 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (active,) = _coconut.data_field_getters(1)  #243 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #243 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('active',))  #243 (line in Coconut source)
class _ArgR(_coconut_union__Reader, _coconut.typing.NamedTuple("_ArgR", [("read", 'ReadM')]), _coconut.union_variant):  #244 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)
    _coconut_is_data = True  #244 (line in Coconut source)
    __match_args__ = ('read',)  #244 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #244 (line in Coconut source)
    def __eq__(self, other):  #244 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #244 (line in Coconut source)
    def __hash__(self):  #244 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #244 (line in Coconut source)
    if not TYPE_CHECKING:  #244 (line in Coconut source)
        read: ReadM  #244 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #244 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #244 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #244 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #244 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #244 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (read,) = _coconut.data_field_getters(1)  #244 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #244 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('read',))  #244 (line in Coconut source)
class _CmdR(_coconut_union__Reader, _coconut.typing.NamedTuple("_CmdR", [("commands", 'T.Tuple[(_coconut.typing.Tuple[str, T.Any]), ...]')]), _coconut.union_variant):  #245 (line in Coconut source)
    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('commands',)  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        commands: T.Tuple[(_coconut.typing.Tuple[str, T.Any]), ...]  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (commands,) = _coconut.data_field_getters(1)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('commands',))  #245 (line in Coconut source)
#: aborts with a ParserFailure (kind "help" for --help, or "info" with a text)
class _AbortR(_coconut_union__Reader, _coconut.typing.NamedTuple("_AbortR", [("kind", 'str'), ("text", 'str')]), _coconut.union_variant):  #247 (line in Coconut source)
    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ('kind', 'text')  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        kind: str  #247 (line in Coconut source)
        text: str  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, text,) = _coconut.data_field_getters(2)  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'text'))  #247 (line in Coconut source)


if TYPE_CHECKING:  #240 (line in Coconut source)
    _Reader = _OptionR | _FlagR | _ArgR | _CmdR | _AbortR  #240 (line in Coconut source)
else:  #240 (line in Coconut source)
    _coconut_union__Reader.__union_variants__ = (_OptionR, _FlagR, _ArgR, _CmdR, _AbortR)  #240 (line in Coconut source)
    _coconut_union__Reader.__union__ = _coconut_union__Reader  #240 (line in Coconut source)
    _Reader = _coconut_union__Reader  #240 (line in Coconut source)

class Option(_coconut.typing.NamedTuple("Option", [("reader", '_Reader'), ("names", 'T.Tuple[str, ...]'), ("props", 'T.Mapping[str, T.Any]')])):  #250 (line in Coconut source)
    """
    data Option a
    -- one option, flag, positional argument, or set of commands
    """  #254 (line in Coconut source)


    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ('reader', 'names', 'props')  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        reader: _Reader  #250 (line in Coconut source)
        names: T.Tuple[str, ...]  #250 (line in Coconut source)
        props: T.Mapping[str, T.Any]  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader, names, props,) = _coconut.data_field_getters(3)  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader', 'names', 'props'))  #250 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #257 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #280 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #284 (line in Coconut source)
class _coconut_union_Parser(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_3]):  #257 (line in Coconut source)
    """
    data Parser a
    -- a tree of options: _Nil is a parsed (or pure) value, _Map and _Ap
    --  come from fmap and <*>, _Alt from <|>, and _Many from many and some
    --  (holding the values so far, and the copy of the inner parser being
    --  filled in, if any)
    """  #264 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    if TYPE_CHECKING:  #257 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parser[_coconut.typing.Any]], ...]]'  #257 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parser[_coconut.typing.Any]]]'  #257 (line in Coconut source)
    else:  #257 (line in Coconut source)
        _coconut_union_variants = ('_Nil', '_Empty', '_Opt', '_Map', '_Ap', '_Alt', '_Many')  #257 (line in Coconut source)

    @staticmethod  #274 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    def __pure__(x: T.Any) -> Parser:  #275 (line in Coconut source)
        return _coconut_tail_call_of(_Nil)(x)  #275 (line in Coconut source)


    @staticmethod  #277 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    def __empty__() -> Parser:  #278 (line in Coconut source)
        return _coconut_tail_call_of(_Empty)()  #278 (line in Coconut source)


    @_coconut_tco  #280 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[_Nil[_coconut_typevar_A_3], _Empty[_coconut_typevar_A_3], _Opt[_coconut_typevar_A_3], _Map[_coconut_typevar_A_3], _Ap[_coconut_typevar_A_3], _Alt[_coconut_typevar_A_3], _Many[_coconut_typevar_A_3]], func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_2]) -> Parser[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #280 (line in Coconut source)
        return _coconut_tail_call_of(_Map)(func, self)  #280 (line in Coconut source)


    @_coconut_tco  #282 (line in Coconut source)
    def __ap__(self: _coconut.typing.Union[_Nil[_coconut_typevar_A_3], _Empty[_coconut_typevar_A_3], _Opt[_coconut_typevar_A_3], _Map[_coconut_typevar_A_3], _Ap[_coconut_typevar_A_3], _Alt[_coconut_typevar_A_3], _Many[_coconut_typevar_A_3]], other: T.Any) -> Parser:  # pyright: ignore[reportGeneralTypeIssues]  #282 (line in Coconut source)
        return _coconut_tail_call_of(_Ap)(self, (asTypeOf)(other, self))  #282 (line in Coconut source)


    @_coconut_tco  #284 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[_Nil[_coconut_typevar_A_3], _Empty[_coconut_typevar_A_3], _Opt[_coconut_typevar_A_3], _Map[_coconut_typevar_A_3], _Ap[_coconut_typevar_A_3], _Alt[_coconut_typevar_A_3], _Many[_coconut_typevar_A_3]], other: Parser[_coconut_typevar_B_3]) -> Parser[_coconut.typing.Union[_coconut_typevar_A_3, _coconut_typevar_B_3]]:  # pyright: ignore[reportGeneralTypeIssues]  #284 (line in Coconut source)
        return _coconut_tail_call_of(_Alt)(self, (asTypeOf)(other, self))  #284 (line in Coconut source)


    @_coconut_tco  #286 (line in Coconut source)
    def __many__(self: _coconut.typing.Union[_Nil[_coconut_typevar_A_3], _Empty[_coconut_typevar_A_3], _Opt[_coconut_typevar_A_3], _Map[_coconut_typevar_A_3], _Ap[_coconut_typevar_A_3], _Alt[_coconut_typevar_A_3], _Many[_coconut_typevar_A_3]]) -> Parser[T.List[_coconut_typevar_A_3]]:  # pyright: ignore[reportGeneralTypeIssues]  #286 (line in Coconut source)
        return _coconut_tail_call_of(_Many)(self, (), False, None)  #286 (line in Coconut source)


    @_coconut_tco  #288 (line in Coconut source)
    def __some__(self: _coconut.typing.Union[_Nil[_coconut_typevar_A_3], _Empty[_coconut_typevar_A_3], _Opt[_coconut_typevar_A_3], _Map[_coconut_typevar_A_3], _Ap[_coconut_typevar_A_3], _Alt[_coconut_typevar_A_3], _Many[_coconut_typevar_A_3]]) -> Parser[T.List[_coconut_typevar_A_3]]:  # pyright: ignore[reportGeneralTypeIssues]  #288 (line in Coconut source)
        return _coconut_tail_call_of(_Many)(self, (), True, None)  #288 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #257 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Parser'))(_coconut_union_Parser)  #257 (line in Coconut source)
if TYPE_CHECKING:  #265 (line in Coconut source)
    class _coconut_data_fields__Nil(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #265 (line in Coconut source)
        __match_args__ = ('value',)  #265 (line in Coconut source)
        def __new__(cls, value: 'T.Any') -> '_Nil[_coconut.typing.Any]':  #265 (line in Coconut source)
            raise _coconut.NotImplementedError()  #265 (line in Coconut source)
        @_coconut.property  #265 (line in Coconut source)
        def value(self) -> 'T.Any':  #265 (line in Coconut source)
            raise _coconut.NotImplementedError()  #265 (line in Coconut source)
else:  #265 (line in Coconut source)
    class _coconut_data_fields__Nil(_coconut.typing.NamedTuple("_Nil", [("value", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #265 (line in Coconut source)
        __slots__ = ()  #265 (line in Coconut source)
class _Nil(_coconut_union_Parser[_coconut_typevar_A_3], _coconut_data_fields__Nil[_coconut_typevar_A_3], _coconut.union_variant):  #265 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    _coconut_is_data = True  #265 (line in Coconut source)
    __match_args__ = ('value',)  #265 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #265 (line in Coconut source)
    def __eq__(self, other):  #265 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #265 (line in Coconut source)
    def __hash__(self):  #265 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        value: T.Any  #265 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #265 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #265 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #265 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #265 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #265 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #265 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #265 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #265 (line in Coconut source)
class _Empty(_coconut_union_Parser[_coconut_typevar_A_3], _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #266 (line in Coconut source)
    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ()  #266 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)

if TYPE_CHECKING:  #267 (line in Coconut source)
    class _coconut_data_fields__Opt(_coconut.typing.Tuple['Option'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #267 (line in Coconut source)
        __match_args__ = ('opt',)  #267 (line in Coconut source)
        def __new__(cls, opt: 'Option') -> '_Opt[_coconut.typing.Any]':  #267 (line in Coconut source)
            raise _coconut.NotImplementedError()  #267 (line in Coconut source)
        @_coconut.property  #267 (line in Coconut source)
        def opt(self) -> 'Option':  #267 (line in Coconut source)
            raise _coconut.NotImplementedError()  #267 (line in Coconut source)
else:  #267 (line in Coconut source)
    class _coconut_data_fields__Opt(_coconut.typing.NamedTuple("_Opt", [("opt", 'Option')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #267 (line in Coconut source)
        __slots__ = ()  #267 (line in Coconut source)
class _Opt(_coconut_union_Parser[_coconut_typevar_A_3], _coconut_data_fields__Opt[_coconut_typevar_A_3], _coconut.union_variant):  #267 (line in Coconut source)
    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ('opt',)  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        opt: Option  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opt,) = _coconut.data_field_getters(1)  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opt',))  #267 (line in Coconut source)
if TYPE_CHECKING:  #268 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #268 (line in Coconut source)
        __match_args__ = ('func', 'parser')  #268 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[T.Any], T.Any]', parser: 'T.Any') -> '_Map[_coconut.typing.Any]':  #268 (line in Coconut source)
            raise _coconut.NotImplementedError()  #268 (line in Coconut source)
        @_coconut.property  #268 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #268 (line in Coconut source)
            raise _coconut.NotImplementedError()  #268 (line in Coconut source)
        @_coconut.property  #268 (line in Coconut source)
        def parser(self) -> 'T.Any':  #268 (line in Coconut source)
            raise _coconut.NotImplementedError()  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.NamedTuple("_Map", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("parser", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #268 (line in Coconut source)
        __slots__ = ()  #268 (line in Coconut source)
class _Map(_coconut_union_Parser[_coconut_typevar_A_3], _coconut_data_fields__Map[_coconut_typevar_A_3], _coconut.union_variant):  #268 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ('func', 'parser')  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #268 (line in Coconut source)
        parser: T.Any  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, parser,) = _coconut.data_field_getters(2)  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'parser'))  #268 (line in Coconut source)
if TYPE_CHECKING:  #269 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #269 (line in Coconut source)
        __match_args__ = ('funcs', 'parser')  #269 (line in Coconut source)
        def __new__(cls, funcs: 'T.Any', parser: 'T.Any') -> '_Ap[_coconut.typing.Any]':  #269 (line in Coconut source)
            raise _coconut.NotImplementedError()  #269 (line in Coconut source)
        @_coconut.property  #269 (line in Coconut source)
        def funcs(self) -> 'T.Any':  #269 (line in Coconut source)
            raise _coconut.NotImplementedError()  #269 (line in Coconut source)
        @_coconut.property  #269 (line in Coconut source)
        def parser(self) -> 'T.Any':  #269 (line in Coconut source)
            raise _coconut.NotImplementedError()  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.typing.NamedTuple("_Ap", [("funcs", 'T.Any'), ("parser", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #269 (line in Coconut source)
        __slots__ = ()  #269 (line in Coconut source)
class _Ap(_coconut_union_Parser[_coconut_typevar_A_3], _coconut_data_fields__Ap[_coconut_typevar_A_3], _coconut.union_variant):  #269 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    _coconut_is_data = True  #269 (line in Coconut source)
    __match_args__ = ('funcs', 'parser')  #269 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #269 (line in Coconut source)
    def __eq__(self, other):  #269 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #269 (line in Coconut source)
    def __hash__(self):  #269 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #269 (line in Coconut source)
    if not TYPE_CHECKING:  #269 (line in Coconut source)
        funcs: T.Any  #269 (line in Coconut source)
        parser: T.Any  #269 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #269 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #269 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #269 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #269 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #269 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (funcs, parser,) = _coconut.data_field_getters(2)  #269 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #269 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('funcs', 'parser'))  #269 (line in Coconut source)
if TYPE_CHECKING:  #270 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #270 (line in Coconut source)
        __match_args__ = ('left', 'right')  #270 (line in Coconut source)
        def __new__(cls, left: 'T.Any', right: 'T.Any') -> '_Alt[_coconut.typing.Any]':  #270 (line in Coconut source)
            raise _coconut.NotImplementedError()  #270 (line in Coconut source)
        @_coconut.property  #270 (line in Coconut source)
        def left(self) -> 'T.Any':  #270 (line in Coconut source)
            raise _coconut.NotImplementedError()  #270 (line in Coconut source)
        @_coconut.property  #270 (line in Coconut source)
        def right(self) -> 'T.Any':  #270 (line in Coconut source)
            raise _coconut.NotImplementedError()  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #270 (line in Coconut source)
        __slots__ = ()  #270 (line in Coconut source)
class _Alt(_coconut_union_Parser[_coconut_typevar_A_3], _coconut_data_fields__Alt[_coconut_typevar_A_3], _coconut.union_variant):  #270 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ('left', 'right')  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        left: T.Any  #270 (line in Coconut source)
        right: T.Any  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #270 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #270 (line in Coconut source)
if TYPE_CHECKING:  #271 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.Tuple['T.Any', 'T.Tuple[T.Any, ...]', 'bool', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #271 (line in Coconut source)
        __match_args__ = ('parser', 'values', 'at_least_one', 'current')  #271 (line in Coconut source)
        def __new__(cls, parser: 'T.Any', values: 'T.Tuple[T.Any, ...]', at_least_one: 'bool', current: 'T.Any') -> '_Many[_coconut.typing.Any]':  #271 (line in Coconut source)
            raise _coconut.NotImplementedError()  #271 (line in Coconut source)
        @_coconut.property  #271 (line in Coconut source)
        def parser(self) -> 'T.Any':  #271 (line in Coconut source)
            raise _coconut.NotImplementedError()  #271 (line in Coconut source)
        @_coconut.property  #271 (line in Coconut source)
        def values(self) -> 'T.Tuple[T.Any, ...]':  #271 (line in Coconut source)
            raise _coconut.NotImplementedError()  #271 (line in Coconut source)
        @_coconut.property  #271 (line in Coconut source)
        def at_least_one(self) -> 'bool':  #271 (line in Coconut source)
            raise _coconut.NotImplementedError()  #271 (line in Coconut source)
        @_coconut.property  #271 (line in Coconut source)
        def current(self) -> 'T.Any':  #271 (line in Coconut source)
            raise _coconut.NotImplementedError()  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    class _coconut_data_fields__Many(_coconut.typing.NamedTuple("_Many", [("parser", 'T.Any'), ("values", 'T.Tuple[T.Any, ...]'), ("at_least_one", 'bool'), ("current", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #271 (line in Coconut source)
        __slots__ = ()  #271 (line in Coconut source)
class _Many(_coconut_union_Parser[_coconut_typevar_A_3], _coconut_data_fields__Many[_coconut_typevar_A_3], _coconut.union_variant):  #271 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('parser', 'values', 'at_least_one', 'current')  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        parser: T.Any  #271 (line in Coconut source)
        values: T.Tuple[T.Any, ...]  #271 (line in Coconut source)
        at_least_one: bool  #271 (line in Coconut source)
        current: T.Any  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parser, values, at_least_one, current,) = _coconut.data_field_getters(4)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parser', 'values', 'at_least_one', 'current'))  #271 (line in Coconut source)

if TYPE_CHECKING:  #257 (line in Coconut source)
    Parser = _coconut.typing.Union[_Nil[_coconut_typevar_A_3], _Empty[_coconut_typevar_A_3], _Opt[_coconut_typevar_A_3], _Map[_coconut_typevar_A_3], _Ap[_coconut_typevar_A_3], _Alt[_coconut_typevar_A_3], _Many[_coconut_typevar_A_3]]  #257 (line in Coconut source)
else:  #257 (line in Coconut source)
    _coconut_union_Parser.__union_variants__ = (_Nil, _Empty, _Opt, _Map, _Ap, _Alt, _Many)  #257 (line in Coconut source)
    _coconut_union_Parser.__union__ = _coconut_union_Parser  #257 (line in Coconut source)
    Parser = _coconut_union_Parser  #257 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def _leaf(reader: _Reader, mod: Mod) -> Parser:  #291 (line in Coconut source)
    return _coconut_tail_call_of(_Opt)(Option(reader, mod.names, mod.props))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaf)  #291 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def option(reader: ReadM[_coconut_typevar_A_4], mod: Mod=_no_mod) -> Parser[_coconut_typevar_A_4]:  #294 (line in Coconut source)
    """
    option :: ReadM a -> Mod OptionFields a -> Parser a
    -- an option with an argument (--name ARG, --name=ARG, -n ARG, or -nARG)
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(_leaf)(_OptionR(reader), mod)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #294 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def strOption(mod: Mod=_no_mod) -> Parser[str]:  #302 (line in Coconut source)
    """
    strOption :: IsString s => Mod OptionFields s -> Parser s
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(option)(str_, mod)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strOption)  #302 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def flag(default: _coconut_typevar_A_5, active: _coconut_typevar_A_5, mod: Mod=_no_mod) -> Parser[_coconut_typevar_A_5]:  #309 (line in Coconut source)
    """
    flag :: a -> a -> Mod FlagFields a -> Parser a
    -- active if the flag is given, and default if not
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(_leaf)(_FlagR(active), (mappend)(mod, value(default)))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flag)  #309 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #317 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def flag_(active: _coconut_typevar_A_6, mod: Mod=_no_mod) -> Parser[_coconut_typevar_A_6]:  #317 (line in Coconut source)
    """
    flag' :: a -> Mod FlagFields a -> Parser a
    -- a flag that has to be given (useful with <|>)
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(_leaf)(_FlagR(active), mod)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flag_)  #317 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def switch(mod: Mod=_no_mod) -> Parser[bool]:  #325 (line in Coconut source)
    """
    switch :: Mod FlagFields Bool -> Parser Bool
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(flag)(False, True, mod)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switch)  #325 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def argument(reader: ReadM[_coconut_typevar_A_7], mod: Mod=_no_mod) -> Parser[_coconut_typevar_A_7]:  #332 (line in Coconut source)
    """
    argument :: ReadM a -> Mod ArgumentFields a -> Parser a
    -- a positional argument
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(_leaf)(_ArgR(reader), mod)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argument)  #332 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def strArgument(mod: Mod=_no_mod) -> Parser[str]:  #340 (line in Coconut source)
    """
    strArgument :: IsString s => Mod ArgumentFields s -> Parser s
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(argument)(str_, mod)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strArgument)  #340 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def subparser(mod: Mod) -> Parser[T.Any]:  #347 (line in Coconut source)
    """
    subparser :: Mod CommandFields a -> Parser a
    -- a command, which parses the rest of the arguments with its own
    --  ParserInfo (give the commands with command(name, info(...)))
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(_leaf)(_CmdR(mod.props.get("commands", ())), (mappend)(metavar("COMMAND"), mod))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subparser)  #347 (line in Coconut source)


def hsubparser(mod: Mod) -> Parser[T.Any]:  #356 (line in Coconut source)
    """
    hsubparser :: Mod CommandFields a -> Parser a
    -- subparser, with --help added to each command
    """  #360 (line in Coconut source)
    _coconut_where_helped_0 = tuple(((name, ParserInfo((apFlipped)(sub.parser, helper), sub.props)) for name, sub in mod.props.get("commands", ())))  #362 (line in Coconut source)


    return subparser(Mod(mod.names, _coconut_frozendict({**mod.props, "commands": _coconut_where_helped_0})))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsubparser)  #356 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def infoOption(text: str, mod: Mod=_no_mod) -> Parser[_coconut.typing.Callable[[T.Any], T.Any]]:  #367 (line in Coconut source)
    """
    infoOption :: String -> Mod OptionFields (a -> a) -> Parser (a -> a)
    -- an option that prints text and exits (as --version does)
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(_leaf)(_AbortR("info", text), (mappend)(mod, value(ident)))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infoOption)  #367 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def simpleVersioner(version: str) -> Parser[_coconut.typing.Callable[[T.Any], T.Any]]:  #375 (line in Coconut source)
    """
    simpleVersioner :: String -> Parser (a -> a)
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(infoOption)(version, (mappend)((mappend)(long("version"), help("Show version information")), hidden))  #379 (line in Coconut source)


#: helper :: Parser (a -> a)
#: -- --help and -h, which print the help text and exit (use p <**> helper)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleVersioner)  #375 (line in Coconut source)


helper: Parser[_coconut.typing.Callable[[T.Any], T.Any]] = _leaf(_AbortR("help", ""), (mappend)((mappend)((mappend)((mappend)(long("help"), short("h")), help("Show this help text")), hidden), value(ident)))  #384 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #384 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #390 (line in Coconut source)
if TYPE_CHECKING:  #390 (line in Coconut source)
    class _coconut_data_fields_ParserInfo(_coconut.typing.Tuple['Parser[_coconut_typevar_A_8]', 'T.Mapping[str, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_8]):  #390 (line in Coconut source)
        __match_args__ = ('parser', 'props')  #390 (line in Coconut source)
        def __new__(cls, parser: 'Parser[_coconut_typevar_A_8]', props: 'T.Mapping[str, T.Any]'):  #390 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #390 (line in Coconut source)
        @_coconut.property  #390 (line in Coconut source)
        def parser(self) -> 'Parser[_coconut_typevar_A_8]':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
        @_coconut.property  #390 (line in Coconut source)
        def props(self) -> 'T.Mapping[str, T.Any]':  #390 (line in Coconut source)
            raise _coconut.NotImplementedError()  #390 (line in Coconut source)
else:  #390 (line in Coconut source)
    class _coconut_data_fields_ParserInfo(_coconut.typing.NamedTuple("ParserInfo", [("parser", 'Parser[_coconut_typevar_A_8]'), ("props", 'T.Mapping[str, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_8]):  #390 (line in Coconut source)
        __slots__ = ()  #390 (line in Coconut source)
class ParserInfo(_coconut_data_fields_ParserInfo[_coconut_typevar_A_8], _coconut.typing.Generic[_coconut_typevar_A_8]):  #390 (line in Coconut source)
    """
    data ParserInfo a
    -- a parser and the text around it in the help
    """  #394 (line in Coconut source)


    __slots__ = ()  #390 (line in Coconut source)
    _coconut_is_data = True  #390 (line in Coconut source)
    __match_args__ = ('parser', 'props')  #390 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #390 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #390 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #390 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #390 (line in Coconut source)
    def __eq__(self, other):  #390 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #390 (line in Coconut source)
    def __hash__(self):  #390 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #390 (line in Coconut source)
    if not TYPE_CHECKING:  #390 (line in Coconut source)
        parser: Parser[_coconut_typevar_A_8]  #390 (line in Coconut source)
        props: T.Mapping[str, T.Any]  #390 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #390 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #390 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #390 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #390 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #390 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parser, props,) = _coconut.data_field_getters(2)  #390 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #390 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parser', 'props'))  #390 (line in Coconut source)

_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #397 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def info(parser: Parser[_coconut_typevar_A_9], mod: Mod=_no_mod) -> ParserInfo[_coconut_typevar_A_9]:  #397 (line in Coconut source)
    """
    info :: Parser a -> InfoMod a -> ParserInfo a
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(ParserInfo)(parser, mod.props)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(info)  #397 (line in Coconut source)


class ParserPrefs(_coconut.typing.NamedTuple("ParserPrefs", [("props", 'T.Mapping[str, T.Any]')])):  #404 (line in Coconut source)
    """
    data ParserPrefs
    """  #407 (line in Coconut source)


    __slots__ = ()  #404 (line in Coconut source)
    _coconut_is_data = True  #404 (line in Coconut source)
    __match_args__ = ('props',)  #404 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #404 (line in Coconut source)
    def __eq__(self, other):  #404 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #404 (line in Coconut source)
    def __hash__(self):  #404 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #404 (line in Coconut source)
    if not TYPE_CHECKING:  #404 (line in Coconut source)
        props: T.Mapping[str, T.Any]  #404 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #404 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #404 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #404 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #404 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #404 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (props,) = _coconut.data_field_getters(1)  #404 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #404 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('props',))  #404 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def prefs(mod: Mod) -> ParserPrefs:  #410 (line in Coconut source)
    """
    prefs :: PrefsMod -> ParserPrefs
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(ParserPrefs)(mod.props)  #414 (line in Coconut source)


#: defaultPrefs :: ParserPrefs
if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefs)  #410 (line in Coconut source)


defaultPrefs: ParserPrefs = ParserPrefs(_coconut_frozendict())  #418 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #418 (line in Coconut source)


# Results:


class ParserFailure(_coconut.typing.NamedTuple("ParserFailure", [("kind", 'str'), ("message", 'str'), ("info", 'ParserInfo'), ("commands", 'T.Tuple[str, ...]'), ("code", 'int'), ("full_help", 'bool')])):  #424 (line in Coconut source)
    """
    newtype ParserFailure h
    -- kind is "error", "help" (for --help), or "info" (for infoOption);
    --  commands are the subcommands it happened in
    """  #429 (line in Coconut source)


    __slots__ = ()  #424 (line in Coconut source)
    _coconut_is_data = True  #424 (line in Coconut source)
    __match_args__ = ('kind', 'message', 'info', 'commands', 'code', 'full_help')  #424 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #424 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #424 (line in Coconut source)
    def __eq__(self, other):  #424 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #424 (line in Coconut source)
    def __hash__(self):  #424 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #424 (line in Coconut source)
    if not TYPE_CHECKING:  #424 (line in Coconut source)
        kind: str  #424 (line in Coconut source)
        message: str  #424 (line in Coconut source)
        info: ParserInfo  #424 (line in Coconut source)
        commands: T.Tuple[str, ...]  #424 (line in Coconut source)
        code: int  #424 (line in Coconut source)
        full_help: bool  #424 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #424 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #424 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #424 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #424 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #424 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, message, info, commands, code, full_help,) = _coconut.data_field_getters(6)  #424 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #424 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'message', 'info', 'commands', 'code', 'full_help'))  #424 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #432 (line in Coconut source)
class _coconut_union_ParserResult(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_10]):  #432 (line in Coconut source)
    """
    data ParserResult a = Success a | Failure (ParserFailure ParserHelp)
    """  #435 (line in Coconut source)
    __slots__ = ()  #432 (line in Coconut source)
    if TYPE_CHECKING:  #432 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ParserResult[_coconut.typing.Any]], ...]]'  #432 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ParserResult[_coconut.typing.Any]]]'  #432 (line in Coconut source)
    else:  #432 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Failure')  #432 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ParserResult'))(_coconut_union_ParserResult)  #432 (line in Coconut source)
if TYPE_CHECKING:  #436 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_10'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_10]):  #436 (line in Coconut source)
        __match_args__ = ('value',)  #436 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_10'):  #436 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #436 (line in Coconut source)
        @_coconut.property  #436 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_10':  #436 (line in Coconut source)
            raise _coconut.NotImplementedError()  #436 (line in Coconut source)
else:  #436 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.NamedTuple("Success", [("value", '_coconut_typevar_A_10')]), _coconut.typing.Generic[_coconut_typevar_A_10]):  #436 (line in Coconut source)
        __slots__ = ()  #436 (line in Coconut source)
class Success(_coconut_union_ParserResult[_coconut_typevar_A_10], _coconut_data_fields_Success[_coconut_typevar_A_10], _coconut.union_variant):  #436 (line in Coconut source)
    __slots__ = ()  #436 (line in Coconut source)
    _coconut_is_data = True  #436 (line in Coconut source)
    __match_args__ = ('value',)  #436 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #436 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #436 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #436 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #436 (line in Coconut source)
    def __eq__(self, other):  #436 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #436 (line in Coconut source)
    def __hash__(self):  #436 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #436 (line in Coconut source)
    if not TYPE_CHECKING:  #436 (line in Coconut source)
        value: _coconut_typevar_A_10  #436 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #436 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #436 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #436 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #436 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #436 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #436 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #436 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #436 (line in Coconut source)
if TYPE_CHECKING:  #437 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.typing.Tuple['ParserFailure'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_10]):  #437 (line in Coconut source)
        __match_args__ = ('failure',)  #437 (line in Coconut source)
        def __new__(cls, failure: 'ParserFailure') -> 'Failure[_coconut.typing.Any]':  #437 (line in Coconut source)
            raise _coconut.NotImplementedError()  #437 (line in Coconut source)
        @_coconut.property  #437 (line in Coconut source)
        def failure(self) -> 'ParserFailure':  #437 (line in Coconut source)
            raise _coconut.NotImplementedError()  #437 (line in Coconut source)
else:  #437 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.typing.NamedTuple("Failure", [("failure", 'ParserFailure')]), _coconut.typing.Generic[_coconut_typevar_A_10]):  #437 (line in Coconut source)
        __slots__ = ()  #437 (line in Coconut source)
class Failure(_coconut_union_ParserResult[_coconut_typevar_A_10], _coconut_data_fields_Failure[_coconut_typevar_A_10], _coconut.union_variant):  #437 (line in Coconut source)
    __slots__ = ()  #437 (line in Coconut source)
    _coconut_is_data = True  #437 (line in Coconut source)
    __match_args__ = ('failure',)  #437 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #437 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #437 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #437 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #437 (line in Coconut source)
    def __eq__(self, other):  #437 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #437 (line in Coconut source)
    def __hash__(self):  #437 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #437 (line in Coconut source)
    if not TYPE_CHECKING:  #437 (line in Coconut source)
        failure: ParserFailure  #437 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #437 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #437 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #437 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #437 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #437 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failure,) = _coconut.data_field_getters(1)  #437 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #437 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failure',))  #437 (line in Coconut source)


if TYPE_CHECKING:  #432 (line in Coconut source)
    ParserResult = _coconut.typing.Union[Success[_coconut_typevar_A_10], Failure[_coconut_typevar_A_10]]  #432 (line in Coconut source)
else:  #432 (line in Coconut source)
    _coconut_union_ParserResult.__union_variants__ = (Success, Failure)  #432 (line in Coconut source)
    _coconut_union_ParserResult.__union__ = _coconut_union_ParserResult  #432 (line in Coconut source)
    ParserResult = _coconut_union_ParserResult  #432 (line in Coconut source)

if TYPE_CHECKING:  #440 (line in Coconut source)
    _coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #440 (line in Coconut source)
    @_coconut_tco  #440 (line in Coconut source)
    def getParseResult(result: ParserResult[_coconut_typevar_A_11]) -> Maybe[_coconut_typevar_A_11]:  #440 (line in Coconut source)
        """
    getParseResult :: ParserResult a -> Maybe a
    """  #440 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #440 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(result: ParserResult[_coconut_typevar_A_11]) -> None:  #440 (line in Coconut source)
        if _coconut.isinstance(result, Success) or _coconut.isinstance(result, Failure):  #440 (line in Coconut source)
            pass  #440 (line in Coconut source)
        else:  #440 (line in Coconut source)
            _coconut.match_must_be_total(result)  #440 (line in Coconut source)

else:  #440 (line in Coconut source)
    @_coconut_tco  #440 (line in Coconut source)
    @_coconut_mark_as_match  #443 (line in Coconut source)
    def getParseResult(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #440 (line in Coconut source)
        """
    getParseResult :: ParserResult a -> Maybe a
    """  #440 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #440 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #440 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #440 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #440 (line in Coconut source)
        if TYPE_CHECKING:  #440 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #440 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #440 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #440 (line in Coconut source)
        if not _coconut_match_check_0:  #445 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Success)):  #445 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #445 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #445 (line in Coconut source)
                if TYPE_CHECKING:  #445 (line in Coconut source)
                    x = _coconut_sentinel  #445 (line in Coconut source)
                if _coconut_match_args_len == 1:  #445 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #445 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Success):  #445 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Success, 'Success', 1)  #445 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #445 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #445 (line in Coconut source)
                            if not _coconut_match_kwargs:  #445 (line in Coconut source)
                                _coconut_match_check_0 = True  #445 (line in Coconut source)
                if _coconut_match_check_0:  #445 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #445 (line in Coconut source)
                        x = _coconut_match_set_name_x  #445 (line in Coconut source)

            if _coconut_match_check_0:  #445 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #445 (line in Coconut source)

        if not _coconut_match_check_0:  #446 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Failure)):  #446 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #446 (line in Coconut source)
                if TYPE_CHECKING:  #446 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #446 (line in Coconut source)
                if _coconut_match_args_len == 1:  #446 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #446 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Failure):  #446 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Failure, 'Failure', 1)  #446 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #446 (line in Coconut source)
                            if not _coconut_match_kwargs:  #446 (line in Coconut source)
                                _coconut_match_check_0 = True  #446 (line in Coconut source)

            if _coconut_match_check_0:  #446 (line in Coconut source)

                    return nothing  #446 (line in Coconut source)


# Running:



        if _coconut_match_check_0 is False:  #440 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getParseResult[A]:', _coconut_match_args)  #440 (line in Coconut source)




class _Ctx(_coconut.typing.NamedTuple("_Ctx", [("info", 'ParserInfo'), ("commands", 'T.Tuple[str, ...]'), ("prefs", 'ParserPrefs')])):  #452 (line in Coconut source)
    __slots__ = ()  #452 (line in Coconut source)
    _coconut_is_data = True  #452 (line in Coconut source)
    __match_args__ = ('info', 'commands', 'prefs')  #452 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #452 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #452 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #452 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #452 (line in Coconut source)
    def __eq__(self, other):  #452 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #452 (line in Coconut source)
    def __hash__(self):  #452 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #452 (line in Coconut source)
    if not TYPE_CHECKING:  #452 (line in Coconut source)
        info: ParserInfo  #452 (line in Coconut source)
        commands: T.Tuple[str, ...]  #452 (line in Coconut source)
        prefs: ParserPrefs  #452 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #452 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #452 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #452 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #452 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #452 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (info, commands, prefs,) = _coconut.data_field_getters(3)  #452 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #452 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('info', 'commands', 'prefs'))  #452 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def _fail(ctx: _Ctx, kind: str, message: str) -> Either:  #455 (line in Coconut source)
    return _coconut_tail_call_of(Left)(ParserFailure(kind, message, ctx.info, ctx.commands, 0 if kind != "error" else ctx.info.props.get("failureCode", 1), ctx.prefs.props.get("showHelpOnError", False)))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #455 (line in Coconut source)


if TYPE_CHECKING:  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    def _eval(p: Parser) -> Maybe:  #468 (line in Coconut source)
        """The value of a parser with the arguments given so far, with defaults for the rest."""  #468 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #468 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(p: Parser) -> None:  #468 (line in Coconut source)
        if _coconut.isinstance(p, _Nil) or _coconut.isinstance(p, _Empty) or _coconut.isinstance(p, _Opt) or _coconut.isinstance(p, _Map) or _coconut.isinstance(p, _Ap) or _coconut.isinstance(p, _Alt) or _coconut.isinstance(p, _Many):  #468 (line in Coconut source)
            pass  #468 (line in Coconut source)
        else:  #468 (line in Coconut source)
            _coconut.match_must_be_total(p)  #468 (line in Coconut source)

else:  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    @_coconut_mark_as_match  #469 (line in Coconut source)
    def _eval(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)
        """The value of a parser with the arguments given so far, with defaults for the rest."""  #468 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #468 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #468 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #468 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #468 (line in Coconut source)
        if TYPE_CHECKING:  #468 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #468 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #468 (line in Coconut source)
        if not _coconut_match_check_1:  #471 (line in Coconut source)
            if not TYPE_CHECKING:  #471 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #471 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], _Nil)):  #471 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #471 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #471 (line in Coconut source)
                if TYPE_CHECKING:  #471 (line in Coconut source)
                    x = _coconut_sentinel  #471 (line in Coconut source)
                if _coconut_match_args_len == 1:  #471 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #471 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, _Nil):  #471 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, _Nil, '_Nil', 1)  #471 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #471 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #471 (line in Coconut source)
                            if not _coconut_match_kwargs:  #471 (line in Coconut source)
                                _coconut_match_check_1 = True  #471 (line in Coconut source)
                if _coconut_match_check_1:  #471 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #471 (line in Coconut source)
                        x = _coconut_match_set_name_x  #471 (line in Coconut source)

            if _coconut_match_check_1:  #471 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #471 (line in Coconut source)

        if not _coconut_match_check_1:  #472 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], _Empty)):  #472 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #472 (line in Coconut source)
                if TYPE_CHECKING:  #472 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #472 (line in Coconut source)
                if _coconut_match_args_len == 1:  #472 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #472 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, _Empty):  #472 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, _Empty, '_Empty', 0)  #472 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #472 (line in Coconut source)
                            if not _coconut_match_kwargs:  #472 (line in Coconut source)
                                _coconut_match_check_1 = True  #472 (line in Coconut source)

            if _coconut_match_check_1:  #472 (line in Coconut source)

                    return nothing  #472 (line in Coconut source)

        if not _coconut_match_check_1:  #473 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], _Opt)):  #473 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #473 (line in Coconut source)
                _coconut_match_set_name_o = _coconut_sentinel  #473 (line in Coconut source)
                if TYPE_CHECKING:  #473 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #473 (line in Coconut source)
                    o = _coconut_sentinel  #473 (line in Coconut source)
                if _coconut_match_args_len == 1:  #473 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #473 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, _Opt):  #473 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, _Opt, '_Opt', 1)  #473 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #473 (line in Coconut source)
                            _coconut_match_set_name_o = _coconut_match_temp_9[0]  #473 (line in Coconut source)
                            if not _coconut_match_kwargs:  #473 (line in Coconut source)
                                _coconut_match_check_1 = True  #473 (line in Coconut source)
                if _coconut_match_check_1:  #473 (line in Coconut source)
                    if _coconut_match_set_name_o is not _coconut_sentinel:  #473 (line in Coconut source)
                        o = _coconut_match_set_name_o  #473 (line in Coconut source)

            if _coconut_match_check_1:  #473 (line in Coconut source)

                    if "value" in o.props:  #473 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(o.props["value"])  #473 (line in Coconut source)
                    return nothing  #473 (line in Coconut source)

        if not _coconut_match_check_1:  #474 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], _Map)):  #474 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #474 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #474 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #474 (line in Coconut source)
                if TYPE_CHECKING:  #474 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #474 (line in Coconut source)
                    func = _coconut_sentinel  #474 (line in Coconut source)
                    q = _coconut_sentinel  #474 (line in Coconut source)
                if _coconut_match_args_len == 1:  #474 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #474 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, _Map):  #474 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, _Map, '_Map', 2)  #474 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #474 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_11[0]  #474 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_11[1]  #474 (line in Coconut source)
                            if not _coconut_match_kwargs:  #474 (line in Coconut source)
                                _coconut_match_check_1 = True  #474 (line in Coconut source)
                if _coconut_match_check_1:  #474 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #474 (line in Coconut source)
                        func = _coconut_match_set_name_func  #474 (line in Coconut source)
                    if _coconut_match_set_name_q is not _coconut_sentinel:  #474 (line in Coconut source)
                        q = _coconut_match_set_name_q  #474 (line in Coconut source)

            if _coconut_match_check_1:  #474 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(func, _eval(q))  #474 (line in Coconut source)

        if not _coconut_match_check_1:  #475 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], _Ap)):  #475 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #475 (line in Coconut source)
                _coconut_match_set_name_funcs = _coconut_sentinel  #475 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #475 (line in Coconut source)
                if TYPE_CHECKING:  #475 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #475 (line in Coconut source)
                    funcs = _coconut_sentinel  #475 (line in Coconut source)
                    q = _coconut_sentinel  #475 (line in Coconut source)
                if _coconut_match_args_len == 1:  #475 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #475 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, _Ap):  #475 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, _Ap, '_Ap', 2)  #475 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #475 (line in Coconut source)
                            _coconut_match_set_name_funcs = _coconut_match_temp_13[0]  #475 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_13[1]  #475 (line in Coconut source)
                            if not _coconut_match_kwargs:  #475 (line in Coconut source)
                                _coconut_match_check_1 = True  #475 (line in Coconut source)
                if _coconut_match_check_1:  #475 (line in Coconut source)
                    if _coconut_match_set_name_funcs is not _coconut_sentinel:  #475 (line in Coconut source)
                        funcs = _coconut_match_set_name_funcs  #475 (line in Coconut source)
                    if _coconut_match_set_name_q is not _coconut_sentinel:  #475 (line in Coconut source)
                        q = _coconut_match_set_name_q  #475 (line in Coconut source)

            if _coconut_match_check_1:  #475 (line in Coconut source)

                    return _coconut_tail_call_of((ap))(_eval(funcs), _eval(q))  #475 (line in Coconut source)

        if not _coconut_match_check_1:  #476 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], _Alt)):  #476 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #476 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #476 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #476 (line in Coconut source)
                if TYPE_CHECKING:  #476 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #476 (line in Coconut source)
                    a = _coconut_sentinel  #476 (line in Coconut source)
                    b = _coconut_sentinel  #476 (line in Coconut source)
                if _coconut_match_args_len == 1:  #476 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #476 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, _Alt):  #476 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, _Alt, '_Alt', 2)  #476 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #476 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_15[0]  #476 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_15[1]  #476 (line in Coconut source)
                            if not _coconut_match_kwargs:  #476 (line in Coconut source)
                                _coconut_match_check_1 = True  #476 (line in Coconut source)
                if _coconut_match_check_1:  #476 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #476 (line in Coconut source)
                        a = _coconut_match_set_name_a  #476 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #476 (line in Coconut source)
                        b = _coconut_match_set_name_b  #476 (line in Coconut source)

            if _coconut_match_check_1:  #476 (line in Coconut source)

                    return _coconut_tail_call_of((alt))(_eval(a), _eval(b))  #476 (line in Coconut source)

        if not _coconut_match_check_1:  #477 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], _Many)):  #477 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #477 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_sentinel  #477 (line in Coconut source)
                _coconut_match_set_name_at_least_one = _coconut_sentinel  #477 (line in Coconut source)
                if TYPE_CHECKING:  #477 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #477 (line in Coconut source)
                    values = _coconut_sentinel  #477 (line in Coconut source)
                    at_least_one = _coconut_sentinel  #477 (line in Coconut source)
                if _coconut_match_args_len == 1:  #477 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #477 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, _Many):  #477 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, _Many, '_Many', 4)  #477 (line in Coconut source)
                        if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_17[3] is None):  #477 (line in Coconut source)
                            _coconut_match_set_name_values = _coconut_match_temp_17[1]  #477 (line in Coconut source)
                            _coconut_match_set_name_at_least_one = _coconut_match_temp_17[2]  #477 (line in Coconut source)
                            if not _coconut_match_kwargs:  #477 (line in Coconut source)
                                _coconut_match_check_1 = True  #477 (line in Coconut source)
                if _coconut_match_check_1:  #477 (line in Coconut source)
                    if _coconut_match_set_name_values is not _coconut_sentinel:  #477 (line in Coconut source)
                        values = _coconut_match_set_name_values  #477 (line in Coconut source)
                    if _coconut_match_set_name_at_least_one is not _coconut_sentinel:  #477 (line in Coconut source)
                        at_least_one = _coconut_match_set_name_at_least_one  #477 (line in Coconut source)

            if _coconut_match_check_1:  #477 (line in Coconut source)

                    if at_least_one and not values:  #477 (line in Coconut source)
                        return nothing  #477 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(list(values))  #477 (line in Coconut source)

        if not _coconut_match_check_1:  #478 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], _Many)):  #478 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #478 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_sentinel  #478 (line in Coconut source)
                _coconut_match_set_name_current = _coconut_sentinel  #478 (line in Coconut source)
                if TYPE_CHECKING:  #478 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #478 (line in Coconut source)
                    values = _coconut_sentinel  #478 (line in Coconut source)
                    current = _coconut_sentinel  #478 (line in Coconut source)
                if _coconut_match_args_len == 1:  #478 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #478 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, _Many):  #478 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, _Many, '_Many', 4)  #478 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #478 (line in Coconut source)
                            _coconut_match_set_name_values = _coconut_match_temp_19[1]  #478 (line in Coconut source)
                            _coconut_match_set_name_current = _coconut_match_temp_19[3]  #478 (line in Coconut source)
                            if not _coconut_match_kwargs:  #478 (line in Coconut source)
                                _coconut_match_check_1 = True  #478 (line in Coconut source)
                if _coconut_match_check_1:  #478 (line in Coconut source)
                    if _coconut_match_set_name_values is not _coconut_sentinel:  #478 (line in Coconut source)
                        values = _coconut_match_set_name_values  #478 (line in Coconut source)
                    if _coconut_match_set_name_current is not _coconut_sentinel:  #478 (line in Coconut source)
                        current = _coconut_match_set_name_current  #478 (line in Coconut source)

            if _coconut_match_check_1:  #478 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(lambda x: list(values) + [x,], _eval(current))  #478 (line in Coconut source)



        if _coconut_match_check_1 is False:  #468 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _eval:', _coconut_match_args)  #468 (line in Coconut source)




if TYPE_CHECKING:  #481 (line in Coconut source)
    _Rebuild: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[Parser], Parser]'  #481 (line in Coconut source)
else:  #481 (line in Coconut source)
    _Rebuild = _coconut_type_alias('_Rebuild', '_coconut.typing.Callable[[Parser], Parser]', _coconut.globals())  #481 (line in Coconut source)



if TYPE_CHECKING:  #484 (line in Coconut source)
    @_coconut_tco  #484 (line in Coconut source)
    def _find(p: Parser, accepts: _coconut.typing.Callable[[Option], bool]) -> Maybe[(_coconut.typing.Tuple[Option, _Rebuild])]:  #484 (line in Coconut source)
        """
    The first option in p (in order) that accepts, with a function that
    puts a parser in its place: <|> commits to the side the option is in,
    and many collects a value each time its inner parser is filled in.
    """  #484 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #484 (line in Coconut source)
else:  #484 (line in Coconut source)
    @_coconut_tco  #484 (line in Coconut source)
    @_coconut_mark_as_match  #489 (line in Coconut source)
    def _find(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #484 (line in Coconut source)
        """
    The first option in p (in order) that accepts, with a function that
    puts a parser in its place: <|> commits to the side the option is in,
    and many collects a value each time its inner parser is filled in.
    """  #484 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #484 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #484 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #484 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #484 (line in Coconut source)
        if TYPE_CHECKING:  #484 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #484 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #484 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #484 (line in Coconut source)
        if not _coconut_match_check_2:  #491 (line in Coconut source)
            if not TYPE_CHECKING:  #491 (line in Coconut source)
                _coconut_case_fact_1 = (1 <= _coconut_match_args_len <= 2)  #491 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], _Opt)):  #491 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #491 (line in Coconut source)
                _coconut_match_set_name_o = _coconut_sentinel  #491 (line in Coconut source)
                _coconut_match_set_name_accepts = _coconut_sentinel  #491 (line in Coconut source)
                if TYPE_CHECKING:  #491 (line in Coconut source)
                    o = _coconut_sentinel  #491 (line in Coconut source)
                    accepts = _coconut_sentinel  #491 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("accepts" in _coconut_match_kwargs)):  #491 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #491 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("accepts")  #491 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, _Opt):  #491 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, _Opt, '_Opt', 1)  #491 (line in Coconut source)
                        _coconut_match_set_name_accepts = _coconut_match_temp_21  #491 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #491 (line in Coconut source)
                            _coconut_match_set_name_o = _coconut_match_temp_22[0]  #491 (line in Coconut source)
                            if not _coconut_match_kwargs:  #491 (line in Coconut source)
                                _coconut_match_check_2 = True  #491 (line in Coconut source)
                if _coconut_match_check_2:  #491 (line in Coconut source)
                    if _coconut_match_set_name_o is not _coconut_sentinel:  #491 (line in Coconut source)
                        o = _coconut_match_set_name_o  #491 (line in Coconut source)
                    if _coconut_match_set_name_accepts is not _coconut_sentinel:  #491 (line in Coconut source)
                        accepts = _coconut_match_set_name_accepts  #491 (line in Coconut source)
                if _coconut_match_check_2 and not (accepts(o)):  #491 (line in Coconut source)
                    _coconut_match_check_2 = False  #491 (line in Coconut source)

            if _coconut_match_check_2:  #491 (line in Coconut source)

                    if TYPE_CHECKING:  #491 (line in Coconut source)
                        assert accepts(o)  #491 (line in Coconut source)
                    return _coconut_tail_call_of(Just)((o, ident))  #491 (line in Coconut source)

        if not _coconut_match_check_2:  #492 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], _Map)):  #492 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #492 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #492 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #492 (line in Coconut source)
                _coconut_match_set_name_accepts = _coconut_sentinel  #492 (line in Coconut source)
                if TYPE_CHECKING:  #492 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #492 (line in Coconut source)
                    func = _coconut_sentinel  #492 (line in Coconut source)
                    q = _coconut_sentinel  #492 (line in Coconut source)
                    accepts = _coconut_sentinel  #492 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("accepts" in _coconut_match_kwargs)):  #492 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #492 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("accepts")  #492 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, _Map):  #492 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_23, _Map, '_Map', 2)  #492 (line in Coconut source)
                        _coconut_match_set_name_accepts = _coconut_match_temp_24  #492 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #492 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_25[0]  #492 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_25[1]  #492 (line in Coconut source)
                            if not _coconut_match_kwargs:  #492 (line in Coconut source)
                                _coconut_match_check_2 = True  #492 (line in Coconut source)
                if _coconut_match_check_2:  #492 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #492 (line in Coconut source)
                        func = _coconut_match_set_name_func  #492 (line in Coconut source)
                    if _coconut_match_set_name_q is not _coconut_sentinel:  #492 (line in Coconut source)
                        q = _coconut_match_set_name_q  #492 (line in Coconut source)
                    if _coconut_match_set_name_accepts is not _coconut_sentinel:  #492 (line in Coconut source)
                        accepts = _coconut_match_set_name_accepts  #492 (line in Coconut source)

            if _coconut_match_check_2:  #492 (line in Coconut source)

                    if TYPE_CHECKING:  #493 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((o, lambda n: _Map(func, put(n)))) for [o, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #493 (line in Coconut source)
                    else:  #493 (line in Coconut source)
                        @_coconut_mark_as_match  #493 (line in Coconut source)
                        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #493 (line in Coconut source)
                            _coconut_match_check_3 = False  #493 (line in Coconut source)
                            _coconut_match_temp_26 = False  #493 (line in Coconut source)
                            _coconut_match_set_name_o = _coconut_sentinel  #493 (line in Coconut source)
                            _coconut_match_set_name_put = _coconut_sentinel  #493 (line in Coconut source)
                            if TYPE_CHECKING:  #493 (line in Coconut source)
                                o = _coconut_sentinel  #493 (line in Coconut source)
                                put = _coconut_sentinel  #493 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #493 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #493 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #493 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #493 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #493 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_args[0]  #493 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_27, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2):  #493 (line in Coconut source)
                                    _coconut_match_temp_26 = _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)  #493 (line in Coconut source)
                                    _coconut_match_set_name_o = _coconut_match_temp_27[0]  #493 (line in Coconut source)
                                    _coconut_match_set_name_put = _coconut_match_temp_27[1]  #493 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #493 (line in Coconut source)
                                        _coconut_match_check_3 = True  #493 (line in Coconut source)
                            if _coconut_match_check_3:  #493 (line in Coconut source)
                                if _coconut_match_set_name_o is not _coconut_sentinel:  #493 (line in Coconut source)
                                    o = _coconut_match_set_name_o  #493 (line in Coconut source)
                                if _coconut_match_set_name_put is not _coconut_sentinel:  #493 (line in Coconut source)
                                    put = _coconut_match_set_name_put  #493 (line in Coconut source)
                            if _coconut_match_check_3 and (_coconut_match_temp_26):  #493 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Map(func, q), accepts) = _find(q, accepts) |> fmap$(def ((o, put)) => (o, n => _Map(func, put(n))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #493 (line in Coconut source)
                            if _coconut_match_check_3 is False:  #493 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(_Map(func, q), accepts) = _find(q, accepts) |> fmap$(def ((o, put)) => (o, n => _Map(func, put(n))))', _coconut_match_args)  #493 (line in Coconut source)
                            return (o, lambda n: _Map(func, put(n)))  #493 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((o, lambda n: _Map(func, put(n)))) for [o, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), _find(q, accepts))  #492 (line in Coconut source)

        if not _coconut_match_check_2:  #493 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], _Ap)):  #493 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #493 (line in Coconut source)
                _coconut_match_set_name_funcs = _coconut_sentinel  #493 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #493 (line in Coconut source)
                _coconut_match_set_name_accepts = _coconut_sentinel  #493 (line in Coconut source)
                if TYPE_CHECKING:  #493 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #493 (line in Coconut source)
                    funcs = _coconut_sentinel  #493 (line in Coconut source)
                    q = _coconut_sentinel  #493 (line in Coconut source)
                    accepts = _coconut_sentinel  #493 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("accepts" in _coconut_match_kwargs)):  #493 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #493 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("accepts")  #493 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, _Ap):  #493 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_28, _Ap, '_Ap', 2)  #493 (line in Coconut source)
                        _coconut_match_set_name_accepts = _coconut_match_temp_29  #493 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #493 (line in Coconut source)
                            _coconut_match_set_name_funcs = _coconut_match_temp_30[0]  #493 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_30[1]  #493 (line in Coconut source)
                            if not _coconut_match_kwargs:  #493 (line in Coconut source)
                                _coconut_match_check_2 = True  #493 (line in Coconut source)
                if _coconut_match_check_2:  #493 (line in Coconut source)
                    if _coconut_match_set_name_funcs is not _coconut_sentinel:  #493 (line in Coconut source)
                        funcs = _coconut_match_set_name_funcs  #493 (line in Coconut source)
                    if _coconut_match_set_name_q is not _coconut_sentinel:  #493 (line in Coconut source)
                        q = _coconut_match_set_name_q  #493 (line in Coconut source)
                    if _coconut_match_set_name_accepts is not _coconut_sentinel:  #493 (line in Coconut source)
                        accepts = _coconut_match_set_name_accepts  #493 (line in Coconut source)

            if _coconut_match_check_2:  #493 (line in Coconut source)

                    if TYPE_CHECKING:  #498 (line in Coconut source)
                        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((o, lambda n: _Ap(put(n), q))) for [o, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #498 (line in Coconut source)
                    else:  #498 (line in Coconut source)
                        @_coconut_mark_as_match  #498 (line in Coconut source)
                        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #498 (line in Coconut source)
                            _coconut_match_check_4 = False  #498 (line in Coconut source)
                            _coconut_match_temp_31 = False  #498 (line in Coconut source)
                            _coconut_match_set_name_o = _coconut_sentinel  #498 (line in Coconut source)
                            _coconut_match_set_name_put = _coconut_sentinel  #498 (line in Coconut source)
                            if TYPE_CHECKING:  #498 (line in Coconut source)
                                o = _coconut_sentinel  #498 (line in Coconut source)
                                put = _coconut_sentinel  #498 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #498 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #498 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #498 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #498 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #498 (line in Coconut source)
                                _coconut_match_temp_32 = _coconut_match_args[0]  #498 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_32, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #498 (line in Coconut source)
                                    _coconut_match_temp_31 = _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)  #498 (line in Coconut source)
                                    _coconut_match_set_name_o = _coconut_match_temp_32[0]  #498 (line in Coconut source)
                                    _coconut_match_set_name_put = _coconut_match_temp_32[1]  #498 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #498 (line in Coconut source)
                                        _coconut_match_check_4 = True  #498 (line in Coconut source)
                            if _coconut_match_check_4:  #498 (line in Coconut source)
                                if _coconut_match_set_name_o is not _coconut_sentinel:  #498 (line in Coconut source)
                                    o = _coconut_match_set_name_o  #498 (line in Coconut source)
                                if _coconut_match_set_name_put is not _coconut_sentinel:  #498 (line in Coconut source)
                                    put = _coconut_match_set_name_put  #498 (line in Coconut source)
                            if _coconut_match_check_4 and (_coconut_match_temp_31):  #498 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_find(funcs, accepts) |> fmap$(def ((o, put)) => (o, n => _Ap(put(n), q)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #498 (line in Coconut source)
                            if _coconut_match_check_4 is False:  #498 (line in Coconut source)
                                raise _coconut_FunctionMatchError('_find(funcs, accepts) |> fmap$(def ((o, put)) => (o, n => _Ap(put(n), q)))', _coconut_match_args)  #498 (line in Coconut source)
                            return (o, lambda n: _Ap(put(n), q))  #498 (line in Coconut source)

                    if TYPE_CHECKING:  #498 (line in Coconut source)
                        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((o, lambda n: _Ap(funcs, put(n)))) for [o, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #498 (line in Coconut source)
                    else:  #498 (line in Coconut source)
                        @_coconut_mark_as_match  #498 (line in Coconut source)
                        def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #498 (line in Coconut source)
                            _coconut_match_check_5 = False  #498 (line in Coconut source)
                            _coconut_match_temp_33 = False  #498 (line in Coconut source)
                            _coconut_match_set_name_o = _coconut_sentinel  #498 (line in Coconut source)
                            _coconut_match_set_name_put = _coconut_sentinel  #498 (line in Coconut source)
                            if TYPE_CHECKING:  #498 (line in Coconut source)
                                o = _coconut_sentinel  #498 (line in Coconut source)
                                put = _coconut_sentinel  #498 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #498 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #498 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #498 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #498 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #498 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_args[0]  #498 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_34, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #498 (line in Coconut source)
                                    _coconut_match_temp_33 = _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)  #498 (line in Coconut source)
                                    _coconut_match_set_name_o = _coconut_match_temp_34[0]  #498 (line in Coconut source)
                                    _coconut_match_set_name_put = _coconut_match_temp_34[1]  #498 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #498 (line in Coconut source)
                                        _coconut_match_check_5 = True  #498 (line in Coconut source)
                            if _coconut_match_check_5:  #498 (line in Coconut source)
                                if _coconut_match_set_name_o is not _coconut_sentinel:  #498 (line in Coconut source)
                                    o = _coconut_match_set_name_o  #498 (line in Coconut source)
                                if _coconut_match_set_name_put is not _coconut_sentinel:  #498 (line in Coconut source)
                                    put = _coconut_match_set_name_put  #498 (line in Coconut source)
                            if _coconut_match_check_5 and (_coconut_match_temp_33):  #498 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_find(q, accepts) |> fmap$(def ((o, put)) => (o, n => _Ap(funcs, put(n))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #498 (line in Coconut source)
                            if _coconut_match_check_5 is False:  #498 (line in Coconut source)
                                raise _coconut_FunctionMatchError('_find(q, accepts) |> fmap$(def ((o, put)) => (o, n => _Ap(funcs, put(n))))', _coconut_match_args)  #498 (line in Coconut source)
                            return (o, lambda n: _Ap(funcs, put(n)))  #498 (line in Coconut source)

                    return _coconut_tail_call_of((alt))(((fmap)(((lambda _coconut_lambda_arg_0: ([((o, lambda n: _Ap(put(n), q))) for [o, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), _find(funcs, accepts))), ((fmap)(((lambda _coconut_lambda_arg_0: ([((o, lambda n: _Ap(funcs, put(n)))) for [o, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2), _find(q, accepts))))  #493 (line in Coconut source)

        if not _coconut_match_check_2:  #498 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], _Alt)):  #498 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #498 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #498 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #498 (line in Coconut source)
                _coconut_match_set_name_accepts = _coconut_sentinel  #498 (line in Coconut source)
                if TYPE_CHECKING:  #498 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #498 (line in Coconut source)
                    a = _coconut_sentinel  #498 (line in Coconut source)
                    b = _coconut_sentinel  #498 (line in Coconut source)
                    accepts = _coconut_sentinel  #498 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("accepts" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #498 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("accepts")  #498 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, _Alt):  #498 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_35, _Alt, '_Alt', 2)  #498 (line in Coconut source)
                        _coconut_match_set_name_accepts = _coconut_match_temp_36  #498 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #498 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_37[0]  #498 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_37[1]  #498 (line in Coconut source)
                            if not _coconut_match_kwargs:  #498 (line in Coconut source)
                                _coconut_match_check_2 = True  #498 (line in Coconut source)
                if _coconut_match_check_2:  #498 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #498 (line in Coconut source)
                        a = _coconut_match_set_name_a  #498 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #498 (line in Coconut source)
                        b = _coconut_match_set_name_b  #498 (line in Coconut source)
                    if _coconut_match_set_name_accepts is not _coconut_sentinel:  #498 (line in Coconut source)
                        accepts = _coconut_match_set_name_accepts  #498 (line in Coconut source)

            if _coconut_match_check_2:  #498 (line in Coconut source)

                    return _coconut_tail_call_of((alt))(_find(a, accepts), _find(b, accepts))  #498 (line in Coconut source)

        if not _coconut_match_check_2:  #499 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], _Many)):  #499 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #499 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #499 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_sentinel  #499 (line in Coconut source)
                _coconut_match_set_name_at_least_one = _coconut_sentinel  #499 (line in Coconut source)
                _coconut_match_set_name_current = _coconut_sentinel  #499 (line in Coconut source)
                _coconut_match_set_name_accepts = _coconut_sentinel  #499 (line in Coconut source)
                if TYPE_CHECKING:  #499 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #499 (line in Coconut source)
                    inner = _coconut_sentinel  #499 (line in Coconut source)
                    values = _coconut_sentinel  #499 (line in Coconut source)
                    at_least_one = _coconut_sentinel  #499 (line in Coconut source)
                    current = _coconut_sentinel  #499 (line in Coconut source)
                    accepts = _coconut_sentinel  #499 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("accepts" in _coconut_match_kwargs)):  #499 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #499 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("accepts")  #499 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, _Many):  #499 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_38, _Many, '_Many', 4)  #499 (line in Coconut source)
                        _coconut_match_set_name_accepts = _coconut_match_temp_39  #499 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #499 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_40[0]  #499 (line in Coconut source)
                            _coconut_match_set_name_values = _coconut_match_temp_40[1]  #499 (line in Coconut source)
                            _coconut_match_set_name_at_least_one = _coconut_match_temp_40[2]  #499 (line in Coconut source)
                            _coconut_match_set_name_current = _coconut_match_temp_40[3]  #499 (line in Coconut source)
                            if not _coconut_match_kwargs:  #499 (line in Coconut source)
                                _coconut_match_check_2 = True  #499 (line in Coconut source)
                if _coconut_match_check_2:  #499 (line in Coconut source)
                    if _coconut_match_set_name_inner is not _coconut_sentinel:  #499 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #499 (line in Coconut source)
                    if _coconut_match_set_name_values is not _coconut_sentinel:  #499 (line in Coconut source)
                        values = _coconut_match_set_name_values  #499 (line in Coconut source)
                    if _coconut_match_set_name_at_least_one is not _coconut_sentinel:  #499 (line in Coconut source)
                        at_least_one = _coconut_match_set_name_at_least_one  #499 (line in Coconut source)
                    if _coconut_match_set_name_current is not _coconut_sentinel:  #499 (line in Coconut source)
                        current = _coconut_match_set_name_current  #499 (line in Coconut source)
                    if _coconut_match_set_name_accepts is not _coconut_sentinel:  #499 (line in Coconut source)
                        accepts = _coconut_match_set_name_accepts  #499 (line in Coconut source)

            if _coconut_match_check_2:  #499 (line in Coconut source)

                    if TYPE_CHECKING:  #500 (line in Coconut source)
                        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((o, lambda n: _collect(inner, values, at_least_one, put(n)))) for [o, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #500 (line in Coconut source)
                    else:  #500 (line in Coconut source)
                        @_coconut_mark_as_match  #500 (line in Coconut source)
                        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #500 (line in Coconut source)
                            _coconut_match_check_6 = False  #500 (line in Coconut source)
                            _coconut_match_temp_41 = False  #500 (line in Coconut source)
                            _coconut_match_set_name_o = _coconut_sentinel  #500 (line in Coconut source)
                            _coconut_match_set_name_put = _coconut_sentinel  #500 (line in Coconut source)
                            if TYPE_CHECKING:  #500 (line in Coconut source)
                                o = _coconut_sentinel  #500 (line in Coconut source)
                                put = _coconut_sentinel  #500 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #500 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #500 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #500 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #500 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #500 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_args[0]  #500 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_42, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2):  #500 (line in Coconut source)
                                    _coconut_match_temp_41 = _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)  #500 (line in Coconut source)
                                    _coconut_match_set_name_o = _coconut_match_temp_42[0]  #500 (line in Coconut source)
                                    _coconut_match_set_name_put = _coconut_match_temp_42[1]  #500 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #500 (line in Coconut source)
                                        _coconut_match_check_6 = True  #500 (line in Coconut source)
                            if _coconut_match_check_6:  #500 (line in Coconut source)
                                if _coconut_match_set_name_o is not _coconut_sentinel:  #500 (line in Coconut source)
                                    o = _coconut_match_set_name_o  #500 (line in Coconut source)
                                if _coconut_match_set_name_put is not _coconut_sentinel:  #500 (line in Coconut source)
                                    put = _coconut_match_set_name_put  #500 (line in Coconut source)
                            if _coconut_match_check_6 and (_coconut_match_temp_41):  #500 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_find(current ?? inner, accepts) |> fmap$(def ((o, put)) => (o, n => _collect(inner, values, at_least_one, put(n))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #500 (line in Coconut source)
                            if _coconut_match_check_6 is False:  #500 (line in Coconut source)
                                raise _coconut_FunctionMatchError('_find(current ?? inner, accepts) |> fmap$(def ((o, put)) => (o, n => _collect(inner, values, at_least_one, put(n))))', _coconut_match_args)  #500 (line in Coconut source)
                            return (o, lambda n: _collect(inner, values, at_least_one, put(n)))  #500 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((o, lambda n: _collect(inner, values, at_least_one, put(n)))) for [o, put] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3), _find((inner if current is None else current), accepts))  #500 (line in Coconut source)

        if not _coconut_match_check_2:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #501 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #501 (line in Coconut source)
            if _coconut_match_args_len == 2:  #501 (line in Coconut source)
                if not _coconut_match_kwargs:  #501 (line in Coconut source)
                    _coconut_match_check_2 = True  #501 (line in Coconut source)

            if _coconut_match_check_2:  #501 (line in Coconut source)

                    return nothing  #501 (line in Coconut source)



        if _coconut_match_check_2 is False:  #484 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _find:', _coconut_match_args)  #484 (line in Coconut source)




@_coconut_tco  #504 (line in Coconut source)
def _collect(inner: Parser, values: T.Tuple[T.Any, ...], at_least_one: bool, filled: Parser) -> Parser:  #504 (line in Coconut source)
    """The _Many after filling in part of its inner parser: a value once it's complete."""  #505 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(_Many(inner, values, at_least_one, filled), lambda x: _Many(inner, values + (x,), at_least_one, None), _eval(filled))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #504 (line in Coconut source)


def _is_option_like(arg: str) -> bool:  #511 (line in Coconut source)
    return arg.startswith("-") and arg != "-"  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_option_like)  #511 (line in Coconut source)


if TYPE_CHECKING:  #514 (line in Coconut source)
    def _split_option(arg: str) -> (_coconut.typing.Tuple[str, Maybe[str]]):  #514 (line in Coconut source)
        """--name=value into ("--name", Just("value")), and -nvalue into ("-n", Just("value"))."""  #514 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #514 (line in Coconut source)
else:  #514 (line in Coconut source)
    @_coconut_mark_as_match  #514 (line in Coconut source)
    def _split_option(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #514 (line in Coconut source)
        """--name=value into ("--name", Just("value")), and -nvalue into ("-n", Just("value"))."""  #514 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #514 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #514 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #514 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #514 (line in Coconut source)
        if TYPE_CHECKING:  #514 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #514 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #514 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #514 (line in Coconut source)
        if not _coconut_match_check_7:  #517 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #517 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #517 (line in Coconut source)
            if TYPE_CHECKING:  #517 (line in Coconut source)
                rest = _coconut_sentinel  #517 (line in Coconut source)
            if _coconut_match_args_len == 1:  #517 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("--")):  #517 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0][2:]  #517 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_43  #517 (line in Coconut source)
                    if not _coconut_match_kwargs:  #517 (line in Coconut source)
                        _coconut_match_check_7 = True  #517 (line in Coconut source)
            if _coconut_match_check_7:  #517 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #517 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #517 (line in Coconut source)

            if _coconut_match_check_7:  #517 (line in Coconut source)

                    name, sep, val = rest.partition("=")  #518 (line in Coconut source)
                    return ("--" + name, Just(val) if sep else nothing)  #519 (line in Coconut source)

        if not _coconut_match_check_7:  #520 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #520 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #520 (line in Coconut source)
            if TYPE_CHECKING:  #520 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #520 (line in Coconut source)
                rest = _coconut_sentinel  #520 (line in Coconut source)
            if _coconut_match_args_len == 1:  #520 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("-")):  #520 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0][1:]  #520 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_44  #520 (line in Coconut source)
                    if not _coconut_match_kwargs:  #520 (line in Coconut source)
                        _coconut_match_check_7 = True  #520 (line in Coconut source)
            if _coconut_match_check_7:  #520 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #520 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #520 (line in Coconut source)

            if _coconut_match_check_7:  #520 (line in Coconut source)

                    return ("-" + rest[:1], Just(rest[1:]) if rest[1:] else nothing)  #520 (line in Coconut source)

        if not _coconut_match_check_7:  #521 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #521 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #521 (line in Coconut source)
            if TYPE_CHECKING:  #521 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #521 (line in Coconut source)
                arg = _coconut_sentinel  #521 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #521 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #521 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_45  #521 (line in Coconut source)
                if not _coconut_match_kwargs:  #521 (line in Coconut source)
                    _coconut_match_check_7 = True  #521 (line in Coconut source)
            if _coconut_match_check_7:  #521 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #521 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #521 (line in Coconut source)

            if _coconut_match_check_7:  #521 (line in Coconut source)

                    return (arg, nothing)  #521 (line in Coconut source)



        if _coconut_match_check_7 is False:  #514 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _split_option:', _coconut_match_args)  #514 (line in Coconut source)




if TYPE_CHECKING:  #524 (line in Coconut source)
    @_coconut_tco  #524 (line in Coconut source)
    def _step(ctx: _Ctx, p: Parser, args: T.Tuple[str, ...], positional_only: bool) -> Either:  #524 (line in Coconut source)
        """Parses args with p, then evaluates it."""  #524 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #524 (line in Coconut source)
else:  #524 (line in Coconut source)
    @_coconut_tco  #524 (line in Coconut source)
    @_coconut_mark_as_match  #525 (line in Coconut source)
    def _step(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #524 (line in Coconut source)
        """Parses args with p, then evaluates it."""  #524 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #524 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #524 (line in Coconut source)
        while True:  #524 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #524 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #524 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #524 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #524 (line in Coconut source)
            if TYPE_CHECKING:  #524 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #524 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #524 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #524 (line in Coconut source)
            if not _coconut_match_check_8:  #527 (line in Coconut source)
                if not TYPE_CHECKING:  #527 (line in Coconut source)
                    _coconut_case_fact_2 = (_coconut_match_args_len == 4)  #527 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2 and ((_coconut.isinstance(_coconut_match_args[2], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[2]) == 0):  #527 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #527 (line in Coconut source)
                    _coconut_match_temp_46 = False  #527 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_sentinel  #527 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #527 (line in Coconut source)
                    if TYPE_CHECKING:  #527 (line in Coconut source)
                        ctx = _coconut_sentinel  #527 (line in Coconut source)
                        p = _coconut_sentinel  #527 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("ctx" not in _coconut_match_kwargs) and ("p" not in _coconut_match_kwargs):  #527 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_args[0]  #527 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_args[1]  #527 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_args[2]  #527 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_47, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 0):  #527 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)  #527 (line in Coconut source)
                            if not _coconut_match_kwargs:  #527 (line in Coconut source)
                                _coconut_match_check_8 = True  #527 (line in Coconut source)
                    if _coconut_match_check_8:  #527 (line in Coconut source)
                        if _coconut_match_set_name_ctx is not _coconut_sentinel:  #527 (line in Coconut source)
                            ctx = _coconut_match_set_name_ctx  #527 (line in Coconut source)
                        if _coconut_match_set_name_p is not _coconut_sentinel:  #527 (line in Coconut source)
                            p = _coconut_match_set_name_p  #527 (line in Coconut source)
                    if _coconut_match_check_8 and (_coconut_match_temp_46):  #527 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #527 (line in Coconut source)

                if _coconut_match_check_8:  #527 (line in Coconut source)

                        return _coconut_tail_call_of((maybe))(_fail(ctx, "error", "Missing: " + " ".join(_missing(p))), Right, _eval(p))  #527 (line in Coconut source)

            if not _coconut_match_check_8:  #528 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #528 (line in Coconut source)
                _coconut_match_temp_48 = False  #528 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_sentinel  #528 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #528 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #528 (line in Coconut source)
                if TYPE_CHECKING:  #528 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #528 (line in Coconut source)
                    ctx = _coconut_sentinel  #528 (line in Coconut source)
                    p = _coconut_sentinel  #528 (line in Coconut source)
                    rest = _coconut_sentinel  #528 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("ctx" not in _coconut_match_kwargs) and ("p" not in _coconut_match_kwargs):  #528 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable)) and (_coconut_match_args[3] is False):  #528 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_args[0]  #528 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_args[1]  #528 (line in Coconut source)
                        _coconut_match_temp_48 = not (_coconut.isinstance(_coconut_match_args[2], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types)  #528 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut.list(_coconut_match_args[2])  #528 (line in Coconut source)
                        if (_coconut.len(_coconut_match_temp_49) >= 1) and (_coconut_match_temp_49[0] == "--"):  #528 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_49[1:]  #528 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_50  #528 (line in Coconut source)
                            if not _coconut_match_kwargs:  #528 (line in Coconut source)
                                _coconut_match_check_8 = True  #528 (line in Coconut source)
                if _coconut_match_check_8:  #528 (line in Coconut source)
                    if _coconut_match_set_name_ctx is not _coconut_sentinel:  #528 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #528 (line in Coconut source)
                    if _coconut_match_set_name_p is not _coconut_sentinel:  #528 (line in Coconut source)
                        p = _coconut_match_set_name_p  #528 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #528 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #528 (line in Coconut source)
                if _coconut_match_check_8 and (_coconut_match_temp_48):  #528 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #528 (line in Coconut source)

                if _coconut_match_check_8:  #528 (line in Coconut source)

                        try:  #528 (line in Coconut source)
                            _coconut_tre_check_0 = _step is _coconut_recursive_func_0  #528 (line in Coconut source)
                        except _coconut.NameError:  #528 (line in Coconut source)
                            _coconut_tre_check_0 = False  #528 (line in Coconut source)
                        if _coconut_tre_check_0:  #528 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(ctx, p, tuple(rest), True)  #528 (line in Coconut source)
                            continue  #528 (line in Coconut source)
                        else:  #528 (line in Coconut source)
                            return _coconut_tail_call_of(_step)(ctx, p, tuple(rest), True)  #528 (line in Coconut source)


            if not _coconut_match_check_8:  #529 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #529 (line in Coconut source)
                _coconut_match_temp_51 = False  #529 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_sentinel  #529 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #529 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #529 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #529 (line in Coconut source)
                if TYPE_CHECKING:  #529 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #529 (line in Coconut source)
                    ctx = _coconut_sentinel  #529 (line in Coconut source)
                    p = _coconut_sentinel  #529 (line in Coconut source)
                    arg = _coconut_sentinel  #529 (line in Coconut source)
                    rest = _coconut_sentinel  #529 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("ctx" not in _coconut_match_kwargs) and ("p" not in _coconut_match_kwargs):  #529 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable)) and (_coconut_match_args[3] is False):  #529 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_args[0]  #529 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_args[1]  #529 (line in Coconut source)
                        _coconut_match_temp_51 = not (_coconut.isinstance(_coconut_match_args[2], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types)  #529 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut.list(_coconut_match_args[2])  #529 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_52) >= 1:  #529 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_52[0]  #529 (line in Coconut source)
                            _coconut_match_temp_53 = _coconut_match_temp_52[1:]  #529 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_53  #529 (line in Coconut source)
                            if not _coconut_match_kwargs:  #529 (line in Coconut source)
                                _coconut_match_check_8 = True  #529 (line in Coconut source)
                if _coconut_match_check_8:  #529 (line in Coconut source)
                    if _coconut_match_set_name_ctx is not _coconut_sentinel:  #529 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #529 (line in Coconut source)
                    if _coconut_match_set_name_p is not _coconut_sentinel:  #529 (line in Coconut source)
                        p = _coconut_match_set_name_p  #529 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #529 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #529 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #529 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #529 (line in Coconut source)
                if _coconut_match_check_8 and not (_is_option_like(arg)):  #529 (line in Coconut source)
                    _coconut_match_check_8 = False  #529 (line in Coconut source)
                if _coconut_match_check_8 and (_coconut_match_temp_51):  #529 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #529 (line in Coconut source)

                if _coconut_match_check_8:  #529 (line in Coconut source)

                        if TYPE_CHECKING:  #529 (line in Coconut source)
                            assert _is_option_like(arg)  #529 (line in Coconut source)
                        return _coconut_tail_call_of(_named)(ctx, p, arg, tuple(rest))  #529 (line in Coconut source)

            if not _coconut_match_check_8:  #530 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #530 (line in Coconut source)
                _coconut_match_temp_54 = False  #530 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_sentinel  #530 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #530 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #530 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #530 (line in Coconut source)
                _coconut_match_set_name_positional_only = _coconut_sentinel  #530 (line in Coconut source)
                if TYPE_CHECKING:  #530 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #530 (line in Coconut source)
                    ctx = _coconut_sentinel  #530 (line in Coconut source)
                    p = _coconut_sentinel  #530 (line in Coconut source)
                    arg = _coconut_sentinel  #530 (line in Coconut source)
                    rest = _coconut_sentinel  #530 (line in Coconut source)
                    positional_only = _coconut_sentinel  #530 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("ctx" not in _coconut_match_kwargs) and ("p" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("positional_only" in _coconut_match_kwargs)):  #530 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable):  #530 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_args[0]  #530 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_args[1]  #530 (line in Coconut source)
                        _coconut_match_temp_54 = not (_coconut.isinstance(_coconut_match_args[2], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types)  #530 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut.list(_coconut_match_args[2])  #530 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("positional_only")  #530 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_55) >= 1:  #530 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_55[0]  #530 (line in Coconut source)
                            _coconut_match_set_name_positional_only = _coconut_match_temp_56  #530 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_temp_55[1:]  #530 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_57  #530 (line in Coconut source)
                            if not _coconut_match_kwargs:  #530 (line in Coconut source)
                                _coconut_match_check_8 = True  #530 (line in Coconut source)
                if _coconut_match_check_8:  #530 (line in Coconut source)
                    if _coconut_match_set_name_ctx is not _coconut_sentinel:  #530 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #530 (line in Coconut source)
                    if _coconut_match_set_name_p is not _coconut_sentinel:  #530 (line in Coconut source)
                        p = _coconut_match_set_name_p  #530 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #530 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #530 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #530 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #530 (line in Coconut source)
                    if _coconut_match_set_name_positional_only is not _coconut_sentinel:  #530 (line in Coconut source)
                        positional_only = _coconut_match_set_name_positional_only  #530 (line in Coconut source)
                if _coconut_match_check_8 and (_coconut_match_temp_54):  #530 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _step:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #530 (line in Coconut source)

                if _coconut_match_check_8:  #530 (line in Coconut source)

                        return _coconut_tail_call_of(_positional)(ctx, p, arg, tuple(rest), positional_only)  #530 (line in Coconut source)



            if _coconut_match_check_8 is False:  #524 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _step:', _coconut_match_args)  #524 (line in Coconut source)
            return None  #524 (line in Coconut source)

    _coconut_recursive_func_0 = _step  #524 (line in Coconut source)



@_coconut_tco  #533 (line in Coconut source)
def _named(ctx: _Ctx, p: Parser, arg: str, rest: T.Tuple[str, ...]) -> Either:  #533 (line in Coconut source)
    name, attached = _split_option(arg)  #534 (line in Coconut source)
    _coconut_case_match_to_0 = _find(p, lambda o: name in o.names and not (isinstance)(o.reader, (_ArgR, _CmdR)))  #535 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #536 (line in Coconut source)
    _coconut_match_temp_58 = False  #536 (line in Coconut source)
    _coconut_match_set_name_o = _coconut_sentinel  #536 (line in Coconut source)
    _coconut_match_set_name_put = _coconut_sentinel  #536 (line in Coconut source)
    if TYPE_CHECKING:  #536 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #536 (line in Coconut source)
        o = _coconut_sentinel  #536 (line in Coconut source)
        put = _coconut_sentinel  #536 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #536 (line in Coconut source)
        _coconut_match_temp_59 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  #536 (line in Coconut source)
        if _coconut_match_temp_59 is not None:  #536 (line in Coconut source)
            _coconut_match_temp_60 = _coconut_match_temp_59[0]  #536 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_60, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_60, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_60) == 2):  #536 (line in Coconut source)
                _coconut_match_temp_58 = _coconut.isinstance(_coconut_match_temp_60, _coconut.str_like_types)  #536 (line in Coconut source)
                _coconut_match_set_name_o = _coconut_match_temp_60[0]  #536 (line in Coconut source)
                _coconut_match_set_name_put = _coconut_match_temp_60[1]  #536 (line in Coconut source)
                _coconut_case_match_check_0 = True  #536 (line in Coconut source)
    if _coconut_case_match_check_0:  #536 (line in Coconut source)
        if _coconut_match_set_name_o is not _coconut_sentinel:  #536 (line in Coconut source)
            o = _coconut_match_set_name_o  #536 (line in Coconut source)
        if _coconut_match_set_name_put is not _coconut_sentinel:  #536 (line in Coconut source)
            put = _coconut_match_set_name_put  #536 (line in Coconut source)
    if _coconut_case_match_check_0 and (_coconut_match_temp_58):  #536 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((o, put)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #536 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #536 (line in Coconut source)
        return _coconut_tail_call_of(_take_named)(ctx, o.reader, put, name, attached, rest)  #537 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #538 (line in Coconut source)
        if TYPE_CHECKING:  #538 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #538 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #538 (line in Coconut source)
            _coconut_match_temp_61 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  #538 (line in Coconut source)
            if _coconut_match_temp_61 is not None:  #538 (line in Coconut source)
                _coconut_case_match_check_0 = True  #538 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #538 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(ctx, "error", "Invalid option `{_coconut_format_0}'".format(_coconut_format_0=(arg)))  #539 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #535 (line in Coconut source)
        if TYPE_CHECKING:  #535 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #535 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #535 (line in Coconut source)
                _coconut.match_already_handled()  #535 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, Just):  #535 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #535 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(_coconut_case_match_to_0)[0]  #535 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #535 (line in Coconut source)
                    _coconut.match_already_handled()  #535 (line in Coconut source)
                else:  #535 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #535 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #535 (line in Coconut source)
            else:  #535 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #535 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #535 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #533 (line in Coconut source)


if TYPE_CHECKING:  #542 (line in Coconut source)
    @_coconut_tco  #542 (line in Coconut source)
    def _take_named(ctx: _Ctx, reader: _Reader, put: _Rebuild, name: str, attached: Maybe[str], rest: T.Tuple[str, ...]) -> Either:  #542 (line in Coconut source)
        """Uses the named option that name matched (with any value attached to it)."""  #542 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #542 (line in Coconut source)
else:  #542 (line in Coconut source)
    @_coconut_tco  #542 (line in Coconut source)
    @_coconut_mark_as_match  #543 (line in Coconut source)
    def _take_named(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #542 (line in Coconut source)
        """Uses the named option that name matched (with any value attached to it)."""  #542 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #542 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #542 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #542 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #542 (line in Coconut source)
        if TYPE_CHECKING:  #542 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #542 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #542 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #542 (line in Coconut source)
        if not _coconut_match_check_9:  #545 (line in Coconut source)
            if not TYPE_CHECKING:  #545 (line in Coconut source)
                _coconut_case_fact_3 = (5 <= _coconut_match_args_len <= 6)  #545 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[1], _OptionR)) and (_coconut.isinstance(_coconut_match_args[4], Just)):  #545 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #545 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_sentinel  #545 (line in Coconut source)
                _coconut_match_set_name_read = _coconut_sentinel  #545 (line in Coconut source)
                _coconut_match_set_name_put = _coconut_sentinel  #545 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #545 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #545 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #545 (line in Coconut source)
                if TYPE_CHECKING:  #545 (line in Coconut source)
                    ctx = _coconut_sentinel  #545 (line in Coconut source)
                    read = _coconut_sentinel  #545 (line in Coconut source)
                    put = _coconut_sentinel  #545 (line in Coconut source)
                    name = _coconut_sentinel  #545 (line in Coconut source)
                    arg = _coconut_sentinel  #545 (line in Coconut source)
                    rest = _coconut_sentinel  #545 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("ctx" not in _coconut_match_kwargs) and ("put" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("rest" in _coconut_match_kwargs)):  #545 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #545 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1]  #545 (line in Coconut source)
                    _coconut_match_set_name_put = _coconut_match_args[2]  #545 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[3]  #545 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[4]  #545 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("rest")  #545 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_62, _OptionR)) and (_coconut.isinstance(_coconut_match_temp_63, Just)):  #545 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_62, _OptionR, '_OptionR', 1)  #545 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_63, Just, 'Just', 1)  #545 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_64  #545 (line in Coconut source)
                        if (_coconut_match_temp_65 is not None) and (_coconut_match_temp_66 is not None):  #545 (line in Coconut source)
                            _coconut_match_set_name_read = _coconut_match_temp_65[0]  #545 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_66[0]  #545 (line in Coconut source)
                            if not _coconut_match_kwargs:  #545 (line in Coconut source)
                                _coconut_match_check_9 = True  #545 (line in Coconut source)
                if _coconut_match_check_9:  #545 (line in Coconut source)
                    if _coconut_match_set_name_ctx is not _coconut_sentinel:  #545 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #545 (line in Coconut source)
                    if _coconut_match_set_name_read is not _coconut_sentinel:  #545 (line in Coconut source)
                        read = _coconut_match_set_name_read  #545 (line in Coconut source)
                    if _coconut_match_set_name_put is not _coconut_sentinel:  #545 (line in Coconut source)
                        put = _coconut_match_set_name_put  #545 (line in Coconut source)
                    if _coconut_match_set_name_name is not _coconut_sentinel:  #545 (line in Coconut source)
                        name = _coconut_match_set_name_name  #545 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #545 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #545 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #545 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #545 (line in Coconut source)

            if _coconut_match_check_9:  #545 (line in Coconut source)

                    return _coconut_tail_call_of(_read_into)(ctx, read, "option {_coconut_format_0}: ".format(_coconut_format_0=(name)), arg, put, rest, False)  #545 (line in Coconut source)

        if not _coconut_match_check_9:  #548 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #548 (line in Coconut source)
            _coconut_match_temp_67 = False  #548 (line in Coconut source)
            _coconut_match_set_name_ctx = _coconut_sentinel  #548 (line in Coconut source)
            _coconut_match_set_name_read = _coconut_sentinel  #548 (line in Coconut source)
            _coconut_match_set_name_put = _coconut_sentinel  #548 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #548 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #548 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #548 (line in Coconut source)
            if TYPE_CHECKING:  #548 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #548 (line in Coconut source)
                ctx = _coconut_sentinel  #548 (line in Coconut source)
                read = _coconut_sentinel  #548 (line in Coconut source)
                put = _coconut_sentinel  #548 (line in Coconut source)
                name = _coconut_sentinel  #548 (line in Coconut source)
                arg = _coconut_sentinel  #548 (line in Coconut source)
                rest = _coconut_sentinel  #548 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("ctx" not in _coconut_match_kwargs) and ("put" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #548 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_args[5], _coconut.abc.Iterable):  #548 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #548 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[1]  #548 (line in Coconut source)
                    _coconut_match_set_name_put = _coconut_match_args[2]  #548 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[3]  #548 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[4]  #548 (line in Coconut source)
                    _coconut_match_temp_67 = not (_coconut.isinstance(_coconut_match_args[5], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[5], _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_args[5], _coconut.str_like_types)  #548 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut.list(_coconut_match_args[5])  #548 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_68, _OptionR)) and (_coconut.isinstance(_coconut_match_temp_69, Nothing)) and (_coconut.len(_coconut_match_temp_70) >= 1):  #548 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_data_fields(_coconut_match_temp_68, _OptionR, '_OptionR', 1)  #548 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_69, Nothing, 'Nothing', 0)  #548 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_70[0]  #548 (line in Coconut source)
                        if (_coconut_match_temp_71 is not None) and (_coconut_match_temp_72 is not None):  #548 (line in Coconut source)
                            _coconut_match_set_name_read = _coconut_match_temp_71[0]  #548 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut_match_temp_70[1:]  #548 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_73  #548 (line in Coconut source)
                            if not _coconut_match_kwargs:  #548 (line in Coconut source)
                                _coconut_match_check_9 = True  #548 (line in Coconut source)
            if _coconut_match_check_9:  #548 (line in Coconut source)
                if _coconut_match_set_name_ctx is not _coconut_sentinel:  #548 (line in Coconut source)
                    ctx = _coconut_match_set_name_ctx  #548 (line in Coconut source)
                if _coconut_match_set_name_read is not _coconut_sentinel:  #548 (line in Coconut source)
                    read = _coconut_match_set_name_read  #548 (line in Coconut source)
                if _coconut_match_set_name_put is not _coconut_sentinel:  #548 (line in Coconut source)
                    put = _coconut_match_set_name_put  #548 (line in Coconut source)
                if _coconut_match_set_name_name is not _coconut_sentinel:  #548 (line in Coconut source)
                    name = _coconut_match_set_name_name  #548 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #548 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #548 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #548 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #548 (line in Coconut source)
            if _coconut_match_check_9 and (_coconut_match_temp_67):  #548 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _take_named:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #548 (line in Coconut source)

            if _coconut_match_check_9:  #548 (line in Coconut source)

                    return _coconut_tail_call_of(_read_into)(ctx, read, "option {_coconut_format_0}: ".format(_coconut_format_0=(name)), arg, put, tuple(rest), False)  #548 (line in Coconut source)

        if not _coconut_match_check_9:  #551 (line in Coconut source)
            if not TYPE_CHECKING:  #551 (line in Coconut source)
                _coconut_case_fact_4 = (_coconut_match_args_len == 6)  #551 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and (_coconut.isinstance(_coconut_match_args[1], _OptionR)) and (_coconut.isinstance(_coconut_match_args[4], Nothing)) and ((_coconut.isinstance(_coconut_match_args[5], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[5], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[5]) == 0):  #551 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #551 (line in Coconut source)
                _coconut_match_temp_74 = False  #551 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_sentinel  #551 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #551 (line in Coconut source)
                if TYPE_CHECKING:  #551 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #551 (line in Coconut source)
                    ctx = _coconut_sentinel  #551 (line in Coconut source)
                    name = _coconut_sentinel  #551 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("ctx" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #551 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #551 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[1]  #551 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[3]  #551 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[4]  #551 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[5]  #551 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_75, _OptionR)) and (_coconut.isinstance(_coconut_match_temp_76, Nothing)) and ((_coconut.isinstance(_coconut_match_temp_77, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_77, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_77) == 0):  #551 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_data_fields(_coconut_match_temp_75, _OptionR, '_OptionR', 1)  #551 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_76, Nothing, 'Nothing', 0)  #551 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut.isinstance(_coconut_match_temp_77, _coconut.str_like_types)  #551 (line in Coconut source)
                        if (_coconut_match_temp_78 is not None) and (_coconut_match_temp_79 is not None):  #551 (line in Coconut source)
                            if not _coconut_match_kwargs:  #551 (line in Coconut source)
                                _coconut_match_check_9 = True  #551 (line in Coconut source)
                if _coconut_match_check_9:  #551 (line in Coconut source)
                    if _coconut_match_set_name_ctx is not _coconut_sentinel:  #551 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #551 (line in Coconut source)
                    if _coconut_match_set_name_name is not _coconut_sentinel:  #551 (line in Coconut source)
                        name = _coconut_match_set_name_name  #551 (line in Coconut source)
                if _coconut_match_check_9 and (_coconut_match_temp_74):  #551 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _take_named:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #551 (line in Coconut source)
# the rest of a bundle of short flags (-abc) is the next argument
            if _coconut_match_check_9:  #551 (line in Coconut source)

                    return _coconut_tail_call_of(_fail)(ctx, "error", "The option `{_coconut_format_0}` expects an argument.".format(_coconut_format_0=(name)))  #551 (line in Coconut source)


        if not _coconut_match_check_9:  #553 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[1], _FlagR)) and (_coconut.isinstance(_coconut_match_args[4], Just)):  #553 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #553 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_sentinel  #553 (line in Coconut source)
                _coconut_match_set_name_active = _coconut_sentinel  #553 (line in Coconut source)
                _coconut_match_set_name_put = _coconut_sentinel  #553 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #553 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_sentinel  #553 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #553 (line in Coconut source)
                if TYPE_CHECKING:  #553 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #553 (line in Coconut source)
                    ctx = _coconut_sentinel  #553 (line in Coconut source)
                    active = _coconut_sentinel  #553 (line in Coconut source)
                    put = _coconut_sentinel  #553 (line in Coconut source)
                    name = _coconut_sentinel  #553 (line in Coconut source)
                    more = _coconut_sentinel  #553 (line in Coconut source)
                    rest = _coconut_sentinel  #553 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("ctx" not in _coconut_match_kwargs) and ("put" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("rest" in _coconut_match_kwargs)):  #553 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #553 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_args[1]  #553 (line in Coconut source)
                    _coconut_match_set_name_put = _coconut_match_args[2]  #553 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[3]  #553 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[4]  #553 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("rest")  #553 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_80, _FlagR)) and (_coconut.isinstance(_coconut_match_temp_81, Just)):  #553 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_match_data_fields(_coconut_match_temp_80, _FlagR, '_FlagR', 1)  #553 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_81, Just, 'Just', 1)  #553 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_82  #553 (line in Coconut source)
                        if (_coconut_match_temp_83 is not None) and (_coconut_match_temp_84 is not None):  #553 (line in Coconut source)
                            _coconut_match_set_name_active = _coconut_match_temp_83[0]  #553 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_match_temp_84[0]  #553 (line in Coconut source)
                            if not _coconut_match_kwargs:  #553 (line in Coconut source)
                                _coconut_match_check_9 = True  #553 (line in Coconut source)
                if _coconut_match_check_9:  #553 (line in Coconut source)
                    if _coconut_match_set_name_ctx is not _coconut_sentinel:  #553 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #553 (line in Coconut source)
                    if _coconut_match_set_name_active is not _coconut_sentinel:  #553 (line in Coconut source)
                        active = _coconut_match_set_name_active  #553 (line in Coconut source)
                    if _coconut_match_set_name_put is not _coconut_sentinel:  #553 (line in Coconut source)
                        put = _coconut_match_set_name_put  #553 (line in Coconut source)
                    if _coconut_match_set_name_name is not _coconut_sentinel:  #553 (line in Coconut source)
                        name = _coconut_match_set_name_name  #553 (line in Coconut source)
                    if _coconut_match_set_name_more is not _coconut_sentinel:  #553 (line in Coconut source)
                        more = _coconut_match_set_name_more  #553 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #553 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #553 (line in Coconut source)
                if _coconut_match_check_9 and not (not name.startswith("--")):  #553 (line in Coconut source)
                    _coconut_match_check_9 = False  #553 (line in Coconut source)

            if _coconut_match_check_9:  #553 (line in Coconut source)

                    if TYPE_CHECKING:  #553 (line in Coconut source)
                        assert not name.startswith("--")  #553 (line in Coconut source)
                    return _coconut_tail_call_of(_step)(ctx, put(_Nil(active)), ("-{_coconut_format_0}".format(_coconut_format_0=(more)),) + rest, False)  #553 (line in Coconut source)

        if not _coconut_match_check_9:  #556 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and (_coconut.isinstance(_coconut_match_args[1], _FlagR)) and (_coconut.isinstance(_coconut_match_args[4], Just)):  #556 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #556 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_sentinel  #556 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #556 (line in Coconut source)
                if TYPE_CHECKING:  #556 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #556 (line in Coconut source)
                    ctx = _coconut_sentinel  #556 (line in Coconut source)
                    name = _coconut_sentinel  #556 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("ctx" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #556 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #556 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[1]  #556 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[3]  #556 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[4]  #556 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_85, _FlagR)) and (_coconut.isinstance(_coconut_match_temp_86, Just)):  #556 (line in Coconut source)
                        _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_85, _FlagR, '_FlagR', 1)  #556 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_match_fields(_coconut_match_temp_86, Just, 'Just', 1)  #556 (line in Coconut source)
                        if (_coconut_match_temp_87 is not None) and (_coconut_match_temp_88 is not None):  #556 (line in Coconut source)
                            if not _coconut_match_kwargs:  #556 (line in Coconut source)
                                _coconut_match_check_9 = True  #556 (line in Coconut source)
                if _coconut_match_check_9:  #556 (line in Coconut source)
                    if _coconut_match_set_name_ctx is not _coconut_sentinel:  #556 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #556 (line in Coconut source)
                    if _coconut_match_set_name_name is not _coconut_sentinel:  #556 (line in Coconut source)
                        name = _coconut_match_set_name_name  #556 (line in Coconut source)

            if _coconut_match_check_9:  #556 (line in Coconut source)

                    return _coconut_tail_call_of(_fail)(ctx, "error", "Invalid option `{_coconut_format_0}': it doesn't take an argument".format(_coconut_format_0=(name)))  #556 (line in Coconut source)

        if not _coconut_match_check_9:  #559 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[1], _FlagR)) and (_coconut.isinstance(_coconut_match_args[4], Nothing)):  #559 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #559 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_sentinel  #559 (line in Coconut source)
                _coconut_match_set_name_active = _coconut_sentinel  #559 (line in Coconut source)
                _coconut_match_set_name_put = _coconut_sentinel  #559 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #559 (line in Coconut source)
                if TYPE_CHECKING:  #559 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #559 (line in Coconut source)
                    ctx = _coconut_sentinel  #559 (line in Coconut source)
                    active = _coconut_sentinel  #559 (line in Coconut source)
                    put = _coconut_sentinel  #559 (line in Coconut source)
                    rest = _coconut_sentinel  #559 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("ctx" not in _coconut_match_kwargs) and ("put" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("rest" in _coconut_match_kwargs)):  #559 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #559 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[1]  #559 (line in Coconut source)
                    _coconut_match_set_name_put = _coconut_match_args[2]  #559 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[4]  #559 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("rest")  #559 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_89, _FlagR)) and (_coconut.isinstance(_coconut_match_temp_90, Nothing)):  #559 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut_match_data_fields(_coconut_match_temp_89, _FlagR, '_FlagR', 1)  #559 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_match_fields(_coconut_match_temp_90, Nothing, 'Nothing', 0)  #559 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_91  #559 (line in Coconut source)
                        if (_coconut_match_temp_92 is not None) and (_coconut_match_temp_93 is not None):  #559 (line in Coconut source)
                            _coconut_match_set_name_active = _coconut_match_temp_92[0]  #559 (line in Coconut source)
                            if not _coconut_match_kwargs:  #559 (line in Coconut source)
                                _coconut_match_check_9 = True  #559 (line in Coconut source)
                if _coconut_match_check_9:  #559 (line in Coconut source)
                    if _coconut_match_set_name_ctx is not _coconut_sentinel:  #559 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #559 (line in Coconut source)
                    if _coconut_match_set_name_active is not _coconut_sentinel:  #559 (line in Coconut source)
                        active = _coconut_match_set_name_active  #559 (line in Coconut source)
                    if _coconut_match_set_name_put is not _coconut_sentinel:  #559 (line in Coconut source)
                        put = _coconut_match_set_name_put  #559 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #559 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #559 (line in Coconut source)

            if _coconut_match_check_9:  #559 (line in Coconut source)

                    return _coconut_tail_call_of(_step)(ctx, put(_Nil(active)), rest, False)  #559 (line in Coconut source)

        if not _coconut_match_check_9:  #560 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and (_coconut.isinstance(_coconut_match_args[1], _AbortR)):  #560 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #560 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_sentinel  #560 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_sentinel  #560 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #560 (line in Coconut source)
                if TYPE_CHECKING:  #560 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #560 (line in Coconut source)
                    ctx = _coconut_sentinel  #560 (line in Coconut source)
                    kind = _coconut_sentinel  #560 (line in Coconut source)
                    text = _coconut_sentinel  #560 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("ctx" not in _coconut_match_kwargs):  #560 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #560 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[1]  #560 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_94, _AbortR):  #560 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_match_data_fields(_coconut_match_temp_94, _AbortR, '_AbortR', 2)  #560 (line in Coconut source)
                        if _coconut_match_temp_95 is not None:  #560 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_95[0]  #560 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_95[1]  #560 (line in Coconut source)
                            if not _coconut_match_kwargs:  #560 (line in Coconut source)
                                _coconut_match_check_9 = True  #560 (line in Coconut source)
                if _coconut_match_check_9:  #560 (line in Coconut source)
                    if _coconut_match_set_name_ctx is not _coconut_sentinel:  #560 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #560 (line in Coconut source)
                    if _coconut_match_set_name_kind is not _coconut_sentinel:  #560 (line in Coconut source)
                        kind = _coconut_match_set_name_kind  #560 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #560 (line in Coconut source)
                        text = _coconut_match_set_name_text  #560 (line in Coconut source)

            if _coconut_match_check_9:  #560 (line in Coconut source)

                    return _coconut_tail_call_of(_fail)(ctx, kind, text)  #560 (line in Coconut source)



        if _coconut_match_check_9 is False:  #542 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take_named:', _coconut_match_args)  #542 (line in Coconut source)




@_coconut_tco  #563 (line in Coconut source)
def _read_into(ctx: _Ctx, read: ReadM, prefix: str, arg: str, put: _Rebuild, rest: T.Tuple[str, ...], positional_only: bool) -> Either:  #563 (line in Coconut source)
    """Reads arg, and puts its value in the parser (going on to the next argument as a tail call)."""  #566 (line in Coconut source)
    _coconut_case_match_to_1 = read.run(arg)  #567 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #568 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #568 (line in Coconut source)
    if TYPE_CHECKING:  #568 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #568 (line in Coconut source)
        x = _coconut_sentinel  #568 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #568 (line in Coconut source)
        _coconut_match_temp_96 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  #568 (line in Coconut source)
        if _coconut_match_temp_96 is not None:  #568 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_96[0]  #568 (line in Coconut source)
            _coconut_case_match_check_1 = True  #568 (line in Coconut source)
    if _coconut_case_match_check_1:  #568 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #568 (line in Coconut source)
            x = _coconut_match_set_name_x  #568 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #568 (line in Coconut source)
        return _coconut_tail_call_of(_step)(ctx, put(_Nil(x)), rest, positional_only)  #569 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #570 (line in Coconut source)
        _coconut_match_set_name_msg = _coconut_sentinel  #570 (line in Coconut source)
        if TYPE_CHECKING:  #570 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #570 (line in Coconut source)
            msg = _coconut_sentinel  #570 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #570 (line in Coconut source)
            _coconut_match_temp_97 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  #570 (line in Coconut source)
            if _coconut_match_temp_97 is not None:  #570 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_97[0]  #570 (line in Coconut source)
                _coconut_case_match_check_1 = True  #570 (line in Coconut source)
        if _coconut_case_match_check_1:  #570 (line in Coconut source)
            if _coconut_match_set_name_msg is not _coconut_sentinel:  #570 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #570 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #570 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(ctx, "error", prefix + msg)  #571 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #567 (line in Coconut source)
        if TYPE_CHECKING:  #567 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #567 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Right) or _coconut.isinstance(_coconut_case_match_to_1, Left):  #567 (line in Coconut source)
                _coconut.match_already_handled()  #567 (line in Coconut source)
            else:  #567 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #567 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #567 (line in Coconut source)

    raise TypeError("not an Either")  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_into)  #563 (line in Coconut source)


def _accepts_positional(arg: str) -> _coconut.typing.Callable[[Option], bool]:  #575 (line in Coconut source)
    return lambda o: (isinstance)(o.reader, _ArgR) or (isinstance)(o.reader, _CmdR) and arg in dict(o.reader.commands)  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accepts_positional)  #575 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def _positional(ctx: _Ctx, p: Parser, arg: str, rest: T.Tuple[str, ...], positional_only: bool) -> Either:  #579 (line in Coconut source)
    _coconut_case_match_to_2 = _find(p, _accepts_positional(arg))  #580 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #581 (line in Coconut source)
    _coconut_match_temp_98 = False  #581 (line in Coconut source)
    _coconut_match_set_name_o = _coconut_sentinel  #581 (line in Coconut source)
    _coconut_match_set_name_put = _coconut_sentinel  #581 (line in Coconut source)
    if TYPE_CHECKING:  #581 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #581 (line in Coconut source)
        o = _coconut_sentinel  #581 (line in Coconut source)
        put = _coconut_sentinel  #581 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #581 (line in Coconut source)
        _coconut_match_temp_99 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  #581 (line in Coconut source)
        if _coconut_match_temp_99 is not None:  #581 (line in Coconut source)
            _coconut_match_temp_100 = _coconut_match_temp_99[0]  #581 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_100, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_100, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_100) == 2):  #581 (line in Coconut source)
                _coconut_match_temp_98 = _coconut.isinstance(_coconut_match_temp_100, _coconut.str_like_types)  #581 (line in Coconut source)
                _coconut_match_set_name_o = _coconut_match_temp_100[0]  #581 (line in Coconut source)
                _coconut_match_set_name_put = _coconut_match_temp_100[1]  #581 (line in Coconut source)
                _coconut_case_match_check_2 = True  #581 (line in Coconut source)
    if _coconut_case_match_check_2:  #581 (line in Coconut source)
        if _coconut_match_set_name_o is not _coconut_sentinel:  #581 (line in Coconut source)
            o = _coconut_match_set_name_o  #581 (line in Coconut source)
        if _coconut_match_set_name_put is not _coconut_sentinel:  #581 (line in Coconut source)
            put = _coconut_match_set_name_put  #581 (line in Coconut source)
    if _coconut_case_match_check_2 and (_coconut_match_temp_98):  #581 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((o, put)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #581 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #581 (line in Coconut source)
        return _coconut_tail_call_of(_take_positional)(ctx, o.reader, put, arg, rest, positional_only)  #582 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #583 (line in Coconut source)
        if TYPE_CHECKING:  #583 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #583 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #583 (line in Coconut source)
            _coconut_match_temp_101 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  #583 (line in Coconut source)
            if _coconut_match_temp_101 is not None:  #583 (line in Coconut source)
                _coconut_case_match_check_2 = True  #583 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #583 (line in Coconut source)
            return _coconut_tail_call_of(_fail)(ctx, "error", "Invalid argument `{_coconut_format_0}'".format(_coconut_format_0=(arg)))  #584 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #580 (line in Coconut source)
        if TYPE_CHECKING:  #580 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #580 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #580 (line in Coconut source)
                _coconut.match_already_handled()  #580 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, Just):  #580 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #580 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.fields_of(Just)(_coconut_case_match_to_2)[0]  #580 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #580 (line in Coconut source)
                    _coconut.match_already_handled()  #580 (line in Coconut source)
                else:  #580 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #580 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #580 (line in Coconut source)
            else:  #580 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #580 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #580 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positional)  #579 (line in Coconut source)


if TYPE_CHECKING:  #587 (line in Coconut source)
    @_coconut_tco  #587 (line in Coconut source)
    def _take_positional(ctx: _Ctx, reader: _Reader, put: _Rebuild, arg: str, rest: T.Tuple[str, ...], positional_only: bool) -> Either:  #587 (line in Coconut source)
        """Uses the argument or command that arg matched."""  #587 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #587 (line in Coconut source)
else:  #587 (line in Coconut source)
    @_coconut_tco  #587 (line in Coconut source)
    @_coconut_mark_as_match  #588 (line in Coconut source)
    def _take_positional(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #587 (line in Coconut source)
        """Uses the argument or command that arg matched."""  #587 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #587 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #587 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #587 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #587 (line in Coconut source)
        if TYPE_CHECKING:  #587 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #587 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #587 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #587 (line in Coconut source)
        if not _coconut_match_check_10:  #590 (line in Coconut source)
            if TYPE_CHECKING or ((2 <= _coconut_match_args_len <= 6)) and (_coconut.isinstance(_coconut_match_args[1], _ArgR)):  #590 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #590 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_sentinel  #590 (line in Coconut source)
                _coconut_match_set_name_read = _coconut_sentinel  #590 (line in Coconut source)
                _coconut_match_set_name_put = _coconut_sentinel  #590 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #590 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #590 (line in Coconut source)
                _coconut_match_set_name_positional_only = _coconut_sentinel  #590 (line in Coconut source)
                if TYPE_CHECKING:  #590 (line in Coconut source)
                    ctx = _coconut_sentinel  #590 (line in Coconut source)
                    read = _coconut_sentinel  #590 (line in Coconut source)
                    put = _coconut_sentinel  #590 (line in Coconut source)
                    arg = _coconut_sentinel  #590 (line in Coconut source)
                    rest = _coconut_sentinel  #590 (line in Coconut source)
                    positional_only = _coconut_sentinel  #590 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 6) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("put" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("rest" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("positional_only" in _coconut_match_kwargs)):  #590 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #590 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[1]  #590 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("put")  #590 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("arg")  #590 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("rest")  #590 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("positional_only")  #590 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_102, _ArgR):  #590 (line in Coconut source)
                        _coconut_match_temp_107 = _coconut_match_data_fields(_coconut_match_temp_102, _ArgR, '_ArgR', 1)  #590 (line in Coconut source)
                        _coconut_match_set_name_put = _coconut_match_temp_103  #590 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_104  #590 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_105  #590 (line in Coconut source)
                        _coconut_match_set_name_positional_only = _coconut_match_temp_106  #590 (line in Coconut source)
                        if _coconut_match_temp_107 is not None:  #590 (line in Coconut source)
                            _coconut_match_set_name_read = _coconut_match_temp_107[0]  #590 (line in Coconut source)
                            if not _coconut_match_kwargs:  #590 (line in Coconut source)
                                _coconut_match_check_10 = True  #590 (line in Coconut source)
                if _coconut_match_check_10:  #590 (line in Coconut source)
                    if _coconut_match_set_name_ctx is not _coconut_sentinel:  #590 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #590 (line in Coconut source)
                    if _coconut_match_set_name_read is not _coconut_sentinel:  #590 (line in Coconut source)
                        read = _coconut_match_set_name_read  #590 (line in Coconut source)
                    if _coconut_match_set_name_put is not _coconut_sentinel:  #590 (line in Coconut source)
                        put = _coconut_match_set_name_put  #590 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #590 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #590 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #590 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #590 (line in Coconut source)
                    if _coconut_match_set_name_positional_only is not _coconut_sentinel:  #590 (line in Coconut source)
                        positional_only = _coconut_match_set_name_positional_only  #590 (line in Coconut source)
# a command parses the rest of the arguments itself
            if _coconut_match_check_10:  #590 (line in Coconut source)

                    return _coconut_tail_call_of(_read_into)(ctx, read, "", arg, put, rest, positional_only)  #590 (line in Coconut source)


        if not _coconut_match_check_10:  #594 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 6)) and (_coconut.isinstance(_coconut_match_args[1], _CmdR)):  #594 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #594 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_sentinel  #594 (line in Coconut source)
                _coconut_match_set_name_commands = _coconut_sentinel  #594 (line in Coconut source)
                _coconut_match_set_name_put = _coconut_sentinel  #594 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #594 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #594 (line in Coconut source)
                if TYPE_CHECKING:  #594 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #594 (line in Coconut source)
                    ctx = _coconut_sentinel  #594 (line in Coconut source)
                    commands = _coconut_sentinel  #594 (line in Coconut source)
                    put = _coconut_sentinel  #594 (line in Coconut source)
                    arg = _coconut_sentinel  #594 (line in Coconut source)
                    rest = _coconut_sentinel  #594 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("ctx" not in _coconut_match_kwargs) and ("put" not in _coconut_match_kwargs) and ("arg" not in _coconut_match_kwargs) and ("rest" not in _coconut_match_kwargs):  #594 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #594 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[1]  #594 (line in Coconut source)
                    _coconut_match_set_name_put = _coconut_match_args[2]  #594 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_args[3]  #594 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_args[4]  #594 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_108, _CmdR):  #594 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_match_data_fields(_coconut_match_temp_108, _CmdR, '_CmdR', 1)  #594 (line in Coconut source)
                        if _coconut_match_temp_109 is not None:  #594 (line in Coconut source)
                            _coconut_match_set_name_commands = _coconut_match_temp_109[0]  #594 (line in Coconut source)
                            if not _coconut_match_kwargs:  #594 (line in Coconut source)
                                _coconut_match_check_10 = True  #594 (line in Coconut source)
                if _coconut_match_check_10:  #594 (line in Coconut source)
                    if _coconut_match_set_name_ctx is not _coconut_sentinel:  #594 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #594 (line in Coconut source)
                    if _coconut_match_set_name_commands is not _coconut_sentinel:  #594 (line in Coconut source)
                        commands = _coconut_match_set_name_commands  #594 (line in Coconut source)
                    if _coconut_match_set_name_put is not _coconut_sentinel:  #594 (line in Coconut source)
                        put = _coconut_match_set_name_put  #594 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #594 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #594 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #594 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #594 (line in Coconut source)

            if _coconut_match_check_10:  #594 (line in Coconut source)

                    sub = dict(commands)[arg]  #595 (line in Coconut source)
                    return _coconut_tail_call_of((either))(Left, lambda x: _step(ctx, put(_Nil(x)), (), False), _step(_Ctx(sub, ctx.commands + (arg,), ctx.prefs), sub.parser, rest, False))  #596 (line in Coconut source)
# (_positional only finds arguments and commands)

        if not _coconut_match_check_10:  #601 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #601 (line in Coconut source)
            _coconut_match_set_name_ctx = _coconut_sentinel  #601 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut_sentinel  #601 (line in Coconut source)
            if TYPE_CHECKING:  #601 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #601 (line in Coconut source)
                ctx = _coconut_sentinel  #601 (line in Coconut source)
                arg = _coconut_sentinel  #601 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("ctx" not in _coconut_match_kwargs) and ("arg" not in _coconut_match_kwargs):  #601 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #601 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_args[3]  #601 (line in Coconut source)
                if not _coconut_match_kwargs:  #601 (line in Coconut source)
                    _coconut_match_check_10 = True  #601 (line in Coconut source)
            if _coconut_match_check_10:  #601 (line in Coconut source)
                if _coconut_match_set_name_ctx is not _coconut_sentinel:  #601 (line in Coconut source)
                    ctx = _coconut_match_set_name_ctx  #601 (line in Coconut source)
                if _coconut_match_set_name_arg is not _coconut_sentinel:  #601 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #601 (line in Coconut source)

            if _coconut_match_check_10:  #601 (line in Coconut source)

                    return _coconut_tail_call_of(_fail)(ctx, "error", "Invalid argument `{_coconut_format_0}'".format(_coconut_format_0=(arg)))  #601 (line in Coconut source)



        if _coconut_match_check_10 is False:  #587 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take_positional:', _coconut_match_args)  #587 (line in Coconut source)




_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #604 (line in Coconut source)

@_coconut_tco  #604 (line in Coconut source)
def execParserPure(parser_prefs: ParserPrefs, parser_info: ParserInfo[_coconut_typevar_A_12], args: _coconut.typing.Iterable[str]) -> ParserResult[_coconut_typevar_A_12]:  #604 (line in Coconut source)
    """
    execParserPure :: ParserPrefs -> ParserInfo a -> [String] -> ParserResult a
    """  #607 (line in Coconut source)
    arg_list = tuple(args)  #608 (line in Coconut source)
    ctx = _Ctx(parser_info, (), parser_prefs)  #609 (line in Coconut source)
    return _coconut_tail_call_of((either))(Failure, Success, (_fail(ctx, "help", "") if not arg_list and parser_prefs.props.get("showHelpOnEmpty", False) else _step(ctx, parser_info.parser, arg_list, False)))  #610 (line in Coconut source)


# Help:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execParserPure)  #604 (line in Coconut source)


def _option_names(o: Option) -> T.List[str]:  #619 (line in Coconut source)
    return sorted(o.names, key=((lambda _coconut_obj: _coconut_obj.startswith("--")) if TYPE_CHECKING else _coconut.operator.methodcaller("startswith", "--")))  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option_names)  #619 (line in Coconut source)


if TYPE_CHECKING:  #622 (line in Coconut source)
    @_coconut_tco  #622 (line in Coconut source)
    def _metavar(o: Option) -> str:  #622 (line in Coconut source)
        """The placeholder for an option's argument (none for a flag)."""  #622 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #622 (line in Coconut source)
else:  #622 (line in Coconut source)
    @_coconut_tco  #622 (line in Coconut source)
    @_coconut_mark_as_match  #623 (line in Coconut source)
    def _metavar(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #622 (line in Coconut source)
        """The placeholder for an option's argument (none for a flag)."""  #622 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #622 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #622 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #622 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #622 (line in Coconut source)
        if TYPE_CHECKING:  #622 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #622 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #622 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #622 (line in Coconut source)
        if not _coconut_match_check_11:  #625 (line in Coconut source)
            if not TYPE_CHECKING:  #625 (line in Coconut source)
                _coconut_case_fact_5 = (_coconut_match_args_len == 1)  #625 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5 and (_coconut.isinstance(_coconut_match_args[0], Option)):  #625 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #625 (line in Coconut source)
                _coconut_match_set_name_props = _coconut_sentinel  #625 (line in Coconut source)
                if TYPE_CHECKING:  #625 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_sentinel  #625 (line in Coconut source)
                    props = _coconut_sentinel  #625 (line in Coconut source)
                if _coconut_match_args_len == 1:  #625 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[0]  #625 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_111, Option):  #625 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_match_data_fields(_coconut_match_temp_111, Option, 'Option', 3)  #625 (line in Coconut source)
                        if _coconut_match_temp_110 is not None:  #625 (line in Coconut source)
                            _coconut_match_set_name_props = _coconut_match_temp_110[2]  #625 (line in Coconut source)
                            if not _coconut_match_kwargs:  #625 (line in Coconut source)
                                _coconut_match_check_11 = True  #625 (line in Coconut source)
                if _coconut_match_check_11:  #625 (line in Coconut source)
                    _coconut_match_check_11 = False  #625 (line in Coconut source)
                    if not _coconut_match_check_11:  #625 (line in Coconut source)
                        _coconut_match_temp_112 = _coconut_match_temp_110[0]  #625 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_112, _OptionR):  #625 (line in Coconut source)
                            _coconut_match_temp_113 = _coconut_match_data_fields(_coconut_match_temp_112, _OptionR, '_OptionR', 1)  #625 (line in Coconut source)
                            if _coconut_match_temp_113 is not None:  #625 (line in Coconut source)
                                _coconut_match_check_11 = True  #625 (line in Coconut source)

                    if not _coconut_match_check_11:  #625 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_temp_110[0]  #625 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_114, _ArgR):  #625 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_data_fields(_coconut_match_temp_114, _ArgR, '_ArgR', 1)  #625 (line in Coconut source)
                            if _coconut_match_temp_115 is not None:  #625 (line in Coconut source)
                                _coconut_match_check_11 = True  #625 (line in Coconut source)


                if _coconut_match_check_11:  #625 (line in Coconut source)
                    if _coconut_match_set_name_props is not _coconut_sentinel:  #625 (line in Coconut source)
                        props = _coconut_match_set_name_props  #625 (line in Coconut source)

            if _coconut_match_check_11:  #625 (line in Coconut source)

                    return _coconut_tail_call_of(props.get)("metavar", "ARG")  #625 (line in Coconut source)

        if not _coconut_match_check_11:  #626 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5 and (_coconut.isinstance(_coconut_match_args[0], Option)):  #626 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #626 (line in Coconut source)
                _coconut_match_set_name_props = _coconut_sentinel  #626 (line in Coconut source)
                if TYPE_CHECKING:  #626 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #626 (line in Coconut source)
                    props = _coconut_sentinel  #626 (line in Coconut source)
                if _coconut_match_args_len == 1:  #626 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[0]  #626 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_116, Option):  #626 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut_match_data_fields(_coconut_match_temp_116, Option, 'Option', 3)  #626 (line in Coconut source)
                        if _coconut_match_temp_117 is not None:  #626 (line in Coconut source)
                            _coconut_match_temp_118 = _coconut_match_temp_117[0]  #626 (line in Coconut source)
                            _coconut_match_set_name_props = _coconut_match_temp_117[2]  #626 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_118, _CmdR):  #626 (line in Coconut source)
                                _coconut_match_temp_119 = _coconut_match_data_fields(_coconut_match_temp_118, _CmdR, '_CmdR', 1)  #626 (line in Coconut source)
                                if _coconut_match_temp_119 is not None:  #626 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #626 (line in Coconut source)
                                        _coconut_match_check_11 = True  #626 (line in Coconut source)
                if _coconut_match_check_11:  #626 (line in Coconut source)
                    if _coconut_match_set_name_props is not _coconut_sentinel:  #626 (line in Coconut source)
                        props = _coconut_match_set_name_props  #626 (line in Coconut source)

            if _coconut_match_check_11:  #626 (line in Coconut source)

                    return _coconut_tail_call_of(props.get)("metavar", "COMMAND")  #626 (line in Coconut source)

        if not _coconut_match_check_11:  #627 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #627 (line in Coconut source)
            if TYPE_CHECKING:  #627 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #627 (line in Coconut source)
            if _coconut_match_args_len == 1:  #627 (line in Coconut source)
                if not _coconut_match_kwargs:  #627 (line in Coconut source)
                    _coconut_match_check_11 = True  #627 (line in Coconut source)

            if _coconut_match_check_11:  #627 (line in Coconut source)

                    return ""  #627 (line in Coconut source)



        if _coconut_match_check_11 is False:  #622 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _metavar:', _coconut_match_args)  #622 (line in Coconut source)




def _brief(o: Option) -> str:  #630 (line in Coconut source)
    """How an option looks in the usage line: (-n|--name NAME), or [-v|--verbose] if it has a default."""  #631 (line in Coconut source)
    _coconut_where_desc_0 = " ".join(filter(None, ["|".join(_option_names(o)), _metavar(o)]))  #637 (line in Coconut source)


    return (("[" + _coconut_where_desc_0 + "]") if "value" in o.props else ("(" + _coconut_where_desc_0 + ")") if len(o.names) > 1 else _coconut_where_desc_0)  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_brief)  #630 (line in Coconut source)


if TYPE_CHECKING:  #640 (line in Coconut source)
    @_coconut_tco  #640 (line in Coconut source)
    def _usage(p: Parser) -> str:  #640 (line in Coconut source)
        """The usage line of a parser."""  #640 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #640 (line in Coconut source)
else:  #640 (line in Coconut source)
    @_coconut_tco  #640 (line in Coconut source)
    @_coconut_mark_as_match  #641 (line in Coconut source)
    def _usage(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #640 (line in Coconut source)
        """The usage line of a parser."""  #640 (line in Coconut source)
        def _coconut_mock_1(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #640 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #640 (line in Coconut source)
        while True:  #640 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #640 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #640 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #640 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #640 (line in Coconut source)
            if TYPE_CHECKING:  #640 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #640 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #640 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #640 (line in Coconut source)
            if not _coconut_match_check_12:  #643 (line in Coconut source)
                if not TYPE_CHECKING:  #643 (line in Coconut source)
                    _coconut_case_fact_6 = (_coconut_match_args_len == 1)  #643 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_6 and (_coconut.isinstance(_coconut_match_args[0], _Opt)):  #643 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #643 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_sentinel  #643 (line in Coconut source)
                    if TYPE_CHECKING:  #643 (line in Coconut source)
                        o = _coconut_sentinel  #643 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #643 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut_match_args[0]  #643 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_120, _Opt):  #643 (line in Coconut source)
                            _coconut_match_temp_121 = _coconut_match_data_fields(_coconut_match_temp_120, _Opt, '_Opt', 1)  #643 (line in Coconut source)
                            if _coconut_match_temp_121 is not None:  #643 (line in Coconut source)
                                _coconut_match_set_name_o = _coconut_match_temp_121[0]  #643 (line in Coconut source)
                                if not _coconut_match_kwargs:  #643 (line in Coconut source)
                                    _coconut_match_check_12 = True  #643 (line in Coconut source)
                    if _coconut_match_check_12:  #643 (line in Coconut source)
                        if _coconut_match_set_name_o is not _coconut_sentinel:  #643 (line in Coconut source)
                            o = _coconut_match_set_name_o  #643 (line in Coconut source)
                    if _coconut_match_check_12 and not (o.props.get("hidden", False)):  #643 (line in Coconut source)
                        _coconut_match_check_12 = False  #643 (line in Coconut source)

                if _coconut_match_check_12:  #643 (line in Coconut source)

                        if TYPE_CHECKING:  #643 (line in Coconut source)
                            assert o.props.get("hidden", False)  #643 (line in Coconut source)
                        return ""  #643 (line in Coconut source)

            if not _coconut_match_check_12:  #644 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_6 and (_coconut.isinstance(_coconut_match_args[0], _Opt)):  #644 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #644 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_sentinel  #644 (line in Coconut source)
                    if TYPE_CHECKING:  #644 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #644 (line in Coconut source)
                        o = _coconut_sentinel  #644 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #644 (line in Coconut source)
                        _coconut_match_temp_122 = _coconut_match_args[0]  #644 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_122, _Opt):  #644 (line in Coconut source)
                            _coconut_match_temp_123 = _coconut_match_data_fields(_coconut_match_temp_122, _Opt, '_Opt', 1)  #644 (line in Coconut source)
                            if _coconut_match_temp_123 is not None:  #644 (line in Coconut source)
                                _coconut_match_set_name_o = _coconut_match_temp_123[0]  #644 (line in Coconut source)
                                if not _coconut_match_kwargs:  #644 (line in Coconut source)
                                    _coconut_match_check_12 = True  #644 (line in Coconut source)
                    if _coconut_match_check_12:  #644 (line in Coconut source)
                        if _coconut_match_set_name_o is not _coconut_sentinel:  #644 (line in Coconut source)
                            o = _coconut_match_set_name_o  #644 (line in Coconut source)

                if _coconut_match_check_12:  #644 (line in Coconut source)

                        return _coconut_tail_call_of(_brief)(o)  #644 (line in Coconut source)

            if not _coconut_match_check_12:  #645 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_6 and (_coconut.isinstance(_coconut_match_args[0], _Map)):  #645 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #645 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #645 (line in Coconut source)
                    if TYPE_CHECKING:  #645 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #645 (line in Coconut source)
                        q = _coconut_sentinel  #645 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #645 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut_match_args[0]  #645 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_124, _Map):  #645 (line in Coconut source)
                            _coconut_match_temp_125 = _coconut_match_data_fields(_coconut_match_temp_124, _Map, '_Map', 2)  #645 (line in Coconut source)
                            if _coconut_match_temp_125 is not None:  #645 (line in Coconut source)
                                _coconut_match_set_name_q = _coconut_match_temp_125[1]  #645 (line in Coconut source)
                                if not _coconut_match_kwargs:  #645 (line in Coconut source)
                                    _coconut_match_check_12 = True  #645 (line in Coconut source)
                    if _coconut_match_check_12:  #645 (line in Coconut source)
                        if _coconut_match_set_name_q is not _coconut_sentinel:  #645 (line in Coconut source)
                            q = _coconut_match_set_name_q  #645 (line in Coconut source)

                if _coconut_match_check_12:  #645 (line in Coconut source)

                        try:  #645 (line in Coconut source)
                            _coconut_tre_check_0 = _usage is _coconut_recursive_func_1  #645 (line in Coconut source)
                        except _coconut.NameError:  #645 (line in Coconut source)
                            _coconut_tre_check_0 = False  #645 (line in Coconut source)
                        if _coconut_tre_check_0:  #645 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(q)  #645 (line in Coconut source)
                            continue  #645 (line in Coconut source)
                        else:  #645 (line in Coconut source)
                            return _coconut_tail_call_of(_usage)(q)  #645 (line in Coconut source)


            if not _coconut_match_check_12:  #646 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_6 and (_coconut.isinstance(_coconut_match_args[0], _Ap)):  #646 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #646 (line in Coconut source)
                    _coconut_match_set_name_funcs = _coconut_sentinel  #646 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #646 (line in Coconut source)
                    if TYPE_CHECKING:  #646 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #646 (line in Coconut source)
                        funcs = _coconut_sentinel  #646 (line in Coconut source)
                        q = _coconut_sentinel  #646 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #646 (line in Coconut source)
                        _coconut_match_temp_126 = _coconut_match_args[0]  #646 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_126, _Ap):  #646 (line in Coconut source)
                            _coconut_match_temp_127 = _coconut_match_data_fields(_coconut_match_temp_126, _Ap, '_Ap', 2)  #646 (line in Coconut source)
                            if _coconut_match_temp_127 is not None:  #646 (line in Coconut source)
                                _coconut_match_set_name_funcs = _coconut_match_temp_127[0]  #646 (line in Coconut source)
                                _coconut_match_set_name_q = _coconut_match_temp_127[1]  #646 (line in Coconut source)
                                if not _coconut_match_kwargs:  #646 (line in Coconut source)
                                    _coconut_match_check_12 = True  #646 (line in Coconut source)
                    if _coconut_match_check_12:  #646 (line in Coconut source)
                        if _coconut_match_set_name_funcs is not _coconut_sentinel:  #646 (line in Coconut source)
                            funcs = _coconut_match_set_name_funcs  #646 (line in Coconut source)
                        if _coconut_match_set_name_q is not _coconut_sentinel:  #646 (line in Coconut source)
                            q = _coconut_match_set_name_q  #646 (line in Coconut source)

                if _coconut_match_check_12:  #646 (line in Coconut source)

                        return " ".join(filter(None, [_usage(funcs), _usage(q)]))  #646 (line in Coconut source)

            if not _coconut_match_check_12:  #647 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_6 and (_coconut.isinstance(_coconut_match_args[0], _Alt)):  #647 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #647 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #647 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #647 (line in Coconut source)
                    if TYPE_CHECKING:  #647 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #647 (line in Coconut source)
                        a = _coconut_sentinel  #647 (line in Coconut source)
                        b = _coconut_sentinel  #647 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #647 (line in Coconut source)
                        _coconut_match_temp_128 = _coconut_match_args[0]  #647 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_128, _Alt):  #647 (line in Coconut source)
                            _coconut_match_temp_129 = _coconut_match_data_fields(_coconut_match_temp_128, _Alt, '_Alt', 2)  #647 (line in Coconut source)
                            if _coconut_match_temp_129 is not None:  #647 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_129[0]  #647 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_129[1]  #647 (line in Coconut source)
                                if not _coconut_match_kwargs:  #647 (line in Coconut source)
                                    _coconut_match_check_12 = True  #647 (line in Coconut source)
                    if _coconut_match_check_12:  #647 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #647 (line in Coconut source)
                            a = _coconut_match_set_name_a  #647 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #647 (line in Coconut source)
                            b = _coconut_match_set_name_b  #647 (line in Coconut source)

                if _coconut_match_check_12:  #647 (line in Coconut source)

                        return _coconut_tail_call_of(_alt_usage)(_usage(a), _usage(b))  #647 (line in Coconut source)

            if not _coconut_match_check_12:  #648 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_6 and (_coconut.isinstance(_coconut_match_args[0], _Many)):  #648 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #648 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #648 (line in Coconut source)
                    _coconut_match_set_name_at_least_one = _coconut_sentinel  #648 (line in Coconut source)
                    if TYPE_CHECKING:  #648 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #648 (line in Coconut source)
                        q = _coconut_sentinel  #648 (line in Coconut source)
                        at_least_one = _coconut_sentinel  #648 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #648 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut_match_args[0]  #648 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_130, _Many):  #648 (line in Coconut source)
                            _coconut_match_temp_131 = _coconut_match_data_fields(_coconut_match_temp_130, _Many, '_Many', 4)  #648 (line in Coconut source)
                            if _coconut_match_temp_131 is not None:  #648 (line in Coconut source)
                                _coconut_match_set_name_q = _coconut_match_temp_131[0]  #648 (line in Coconut source)
                                _coconut_match_set_name_at_least_one = _coconut_match_temp_131[2]  #648 (line in Coconut source)
                                if not _coconut_match_kwargs:  #648 (line in Coconut source)
                                    _coconut_match_check_12 = True  #648 (line in Coconut source)
                    if _coconut_match_check_12:  #648 (line in Coconut source)
                        if _coconut_match_set_name_q is not _coconut_sentinel:  #648 (line in Coconut source)
                            q = _coconut_match_set_name_q  #648 (line in Coconut source)
                        if _coconut_match_set_name_at_least_one is not _coconut_sentinel:  #648 (line in Coconut source)
                            at_least_one = _coconut_match_set_name_at_least_one  #648 (line in Coconut source)

                if _coconut_match_check_12:  #648 (line in Coconut source)

                        return _coconut_tail_call_of(((lambda u: "" if not u else "{_coconut_format_0}...".format(_coconut_format_0=(u)) if at_least_one else "[{_coconut_format_0}...]".format(_coconut_format_0=(u)))))(_usage(q))  #648 (line in Coconut source)

            if not _coconut_match_check_12:  #651 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #651 (line in Coconut source)
                if TYPE_CHECKING:  #651 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #651 (line in Coconut source)
                if _coconut_match_args_len == 1:  #651 (line in Coconut source)
                    if not _coconut_match_kwargs:  #651 (line in Coconut source)
                        _coconut_match_check_12 = True  #651 (line in Coconut source)

                if _coconut_match_check_12:  #651 (line in Coconut source)

                        return ""  #651 (line in Coconut source)



            if _coconut_match_check_12 is False:  #640 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _usage:', _coconut_match_args)  #640 (line in Coconut source)
            return None  #640 (line in Coconut source)

    _coconut_recursive_func_1 = _usage  #640 (line in Coconut source)



if TYPE_CHECKING:  #654 (line in Coconut source)
    def _alt_usage(a: str, b: str) -> str:  #654 (line in Coconut source)
        """a <|> b in the usage line: optional if either side is pure."""  #654 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #654 (line in Coconut source)
else:  #654 (line in Coconut source)
    @_coconut_mark_as_match  #654 (line in Coconut source)
    def _alt_usage(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #654 (line in Coconut source)
        """a <|> b in the usage line: optional if either side is pure."""  #654 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #654 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #654 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #654 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #654 (line in Coconut source)
        if TYPE_CHECKING:  #654 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #654 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #654 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #654 (line in Coconut source)
        if not _coconut_match_check_13:  #657 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #657 (line in Coconut source)
            if _coconut_match_args_len == 2:  #657 (line in Coconut source)
                if (_coconut_match_args[0] == "") and (_coconut_match_args[1] == ""):  #657 (line in Coconut source)
                    if not _coconut_match_kwargs:  #657 (line in Coconut source)
                        _coconut_match_check_13 = True  #657 (line in Coconut source)

            if _coconut_match_check_13:  #657 (line in Coconut source)

                    return ""  #657 (line in Coconut source)

        if not _coconut_match_check_13:  #658 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #658 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #658 (line in Coconut source)
            if TYPE_CHECKING:  #658 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #658 (line in Coconut source)
                a = _coconut_sentinel  #658 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #658 (line in Coconut source)
                if _coconut_match_args[1] == "":  #658 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0]  #658 (line in Coconut source)
                    if not _coconut_match_kwargs:  #658 (line in Coconut source)
                        _coconut_match_check_13 = True  #658 (line in Coconut source)
            if _coconut_match_check_13:  #658 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #658 (line in Coconut source)
                    a = _coconut_match_set_name_a  #658 (line in Coconut source)

            if _coconut_match_check_13:  #658 (line in Coconut source)

                    return a if a.startswith("[") else "[{_coconut_format_0}]".format(_coconut_format_0=(a))  #658 (line in Coconut source)

        if not _coconut_match_check_13:  #659 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #659 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #659 (line in Coconut source)
            if TYPE_CHECKING:  #659 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #659 (line in Coconut source)
                b = _coconut_sentinel  #659 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #659 (line in Coconut source)
                if _coconut_match_args[0] == "":  #659 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #659 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_132  #659 (line in Coconut source)
                    if not _coconut_match_kwargs:  #659 (line in Coconut source)
                        _coconut_match_check_13 = True  #659 (line in Coconut source)
            if _coconut_match_check_13:  #659 (line in Coconut source)
                if _coconut_match_set_name_b is not _coconut_sentinel:  #659 (line in Coconut source)
                    b = _coconut_match_set_name_b  #659 (line in Coconut source)

            if _coconut_match_check_13:  #659 (line in Coconut source)

                    return b if b.startswith("[") else "[{_coconut_format_0}]".format(_coconut_format_0=(b))  #659 (line in Coconut source)

        if not _coconut_match_check_13:  #660 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #660 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #660 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #660 (line in Coconut source)
            if TYPE_CHECKING:  #660 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #660 (line in Coconut source)
                a = _coconut_sentinel  #660 (line in Coconut source)
                b = _coconut_sentinel  #660 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #660 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #660 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #660 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_133  #660 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_134  #660 (line in Coconut source)
                if not _coconut_match_kwargs:  #660 (line in Coconut source)
                    _coconut_match_check_13 = True  #660 (line in Coconut source)
            if _coconut_match_check_13:  #660 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #660 (line in Coconut source)
                    a = _coconut_match_set_name_a  #660 (line in Coconut source)
                if _coconut_match_set_name_b is not _coconut_sentinel:  #660 (line in Coconut source)
                    b = _coconut_match_set_name_b  #660 (line in Coconut source)

            if _coconut_match_check_13:  #660 (line in Coconut source)

                    return "({_coconut_format_0} | {_coconut_format_1})".format(_coconut_format_0=(a), _coconut_format_1=(b))  #660 (line in Coconut source)



        if _coconut_match_check_13 is False:  #654 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt_usage:', _coconut_match_args)  #654 (line in Coconut source)




if TYPE_CHECKING:  #663 (line in Coconut source)
    @_coconut_tco  #663 (line in Coconut source)
    def _missing(p: Parser) -> T.List[str]:  #663 (line in Coconut source)
        """The parts of a parser that weren't given and have no default."""  #663 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #663 (line in Coconut source)
else:  #663 (line in Coconut source)
    @_coconut_tco  #663 (line in Coconut source)
    @_coconut_mark_as_match  #664 (line in Coconut source)
    def _missing(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #663 (line in Coconut source)
        """The parts of a parser that weren't given and have no default."""  #663 (line in Coconut source)
        def _coconut_mock_2(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #663 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #663 (line in Coconut source)
        while True:  #663 (line in Coconut source)

            _coconut_match_check_14 = False  # type: _coconut.bool  #663 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #663 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #663 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #663 (line in Coconut source)
            if TYPE_CHECKING:  #663 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #663 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #663 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #663 (line in Coconut source)
            if not _coconut_match_check_14:  #666 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #666 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #666 (line in Coconut source)
                if TYPE_CHECKING:  #666 (line in Coconut source)
                    p = _coconut_sentinel  #666 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #666 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #666 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_135  #666 (line in Coconut source)
                    if not _coconut_match_kwargs:  #666 (line in Coconut source)
                        _coconut_match_check_14 = True  #666 (line in Coconut source)
                if _coconut_match_check_14:  #666 (line in Coconut source)
                    if _coconut_match_set_name_p is not _coconut_sentinel:  #666 (line in Coconut source)
                        p = _coconut_match_set_name_p  #666 (line in Coconut source)
                if _coconut_match_check_14 and not ((isinstance)(_eval(p), Just)):  #666 (line in Coconut source)
                    _coconut_match_check_14 = False  #666 (line in Coconut source)

                if _coconut_match_check_14:  #666 (line in Coconut source)

                        if TYPE_CHECKING:  #666 (line in Coconut source)
                            assert (isinstance)(_eval(p), Just)  #666 (line in Coconut source)
                        return []  #666 (line in Coconut source)

            if not _coconut_match_check_14:  #667 (line in Coconut source)
                if not TYPE_CHECKING:  #667 (line in Coconut source)
                    _coconut_case_fact_7 = (_coconut_match_args_len == 1)  #667 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_7 and (_coconut.isinstance(_coconut_match_args[0], _Opt)):  #667 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #667 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_sentinel  #667 (line in Coconut source)
                    if TYPE_CHECKING:  #667 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #667 (line in Coconut source)
                        o = _coconut_sentinel  #667 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #667 (line in Coconut source)
                        _coconut_match_temp_136 = _coconut_match_args[0]  #667 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_136, _Opt):  #667 (line in Coconut source)
                            _coconut_match_temp_137 = _coconut_match_data_fields(_coconut_match_temp_136, _Opt, '_Opt', 1)  #667 (line in Coconut source)
                            if _coconut_match_temp_137 is not None:  #667 (line in Coconut source)
                                _coconut_match_set_name_o = _coconut_match_temp_137[0]  #667 (line in Coconut source)
                                if not _coconut_match_kwargs:  #667 (line in Coconut source)
                                    _coconut_match_check_14 = True  #667 (line in Coconut source)
                    if _coconut_match_check_14:  #667 (line in Coconut source)
                        if _coconut_match_set_name_o is not _coconut_sentinel:  #667 (line in Coconut source)
                            o = _coconut_match_set_name_o  #667 (line in Coconut source)

                if _coconut_match_check_14:  #667 (line in Coconut source)

                        return [_brief(o),]  #667 (line in Coconut source)

            if not _coconut_match_check_14:  #668 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_7 and (_coconut.isinstance(_coconut_match_args[0], _Map)):  #668 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #668 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #668 (line in Coconut source)
                    if TYPE_CHECKING:  #668 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #668 (line in Coconut source)
                        q = _coconut_sentinel  #668 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #668 (line in Coconut source)
                        _coconut_match_temp_138 = _coconut_match_args[0]  #668 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_138, _Map):  #668 (line in Coconut source)
                            _coconut_match_temp_139 = _coconut_match_data_fields(_coconut_match_temp_138, _Map, '_Map', 2)  #668 (line in Coconut source)
                            if _coconut_match_temp_139 is not None:  #668 (line in Coconut source)
                                _coconut_match_set_name_q = _coconut_match_temp_139[1]  #668 (line in Coconut source)
                                if not _coconut_match_kwargs:  #668 (line in Coconut source)
                                    _coconut_match_check_14 = True  #668 (line in Coconut source)
                    if _coconut_match_check_14:  #668 (line in Coconut source)
                        if _coconut_match_set_name_q is not _coconut_sentinel:  #668 (line in Coconut source)
                            q = _coconut_match_set_name_q  #668 (line in Coconut source)

                if _coconut_match_check_14:  #668 (line in Coconut source)

                        try:  #668 (line in Coconut source)
                            _coconut_tre_check_0 = _missing is _coconut_recursive_func_2  #668 (line in Coconut source)
                        except _coconut.NameError:  #668 (line in Coconut source)
                            _coconut_tre_check_0 = False  #668 (line in Coconut source)
                        if _coconut_tre_check_0:  #668 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(q)  #668 (line in Coconut source)
                            continue  #668 (line in Coconut source)
                        else:  #668 (line in Coconut source)
                            return _coconut_tail_call_of(_missing)(q)  #668 (line in Coconut source)


            if not _coconut_match_check_14:  #669 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_7 and (_coconut.isinstance(_coconut_match_args[0], _Ap)):  #669 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #669 (line in Coconut source)
                    _coconut_match_set_name_funcs = _coconut_sentinel  #669 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #669 (line in Coconut source)
                    if TYPE_CHECKING:  #669 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #669 (line in Coconut source)
                        funcs = _coconut_sentinel  #669 (line in Coconut source)
                        q = _coconut_sentinel  #669 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #669 (line in Coconut source)
                        _coconut_match_temp_140 = _coconut_match_args[0]  #669 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_140, _Ap):  #669 (line in Coconut source)
                            _coconut_match_temp_141 = _coconut_match_data_fields(_coconut_match_temp_140, _Ap, '_Ap', 2)  #669 (line in Coconut source)
                            if _coconut_match_temp_141 is not None:  #669 (line in Coconut source)
                                _coconut_match_set_name_funcs = _coconut_match_temp_141[0]  #669 (line in Coconut source)
                                _coconut_match_set_name_q = _coconut_match_temp_141[1]  #669 (line in Coconut source)
                                if not _coconut_match_kwargs:  #669 (line in Coconut source)
                                    _coconut_match_check_14 = True  #669 (line in Coconut source)
                    if _coconut_match_check_14:  #669 (line in Coconut source)
                        if _coconut_match_set_name_funcs is not _coconut_sentinel:  #669 (line in Coconut source)
                            funcs = _coconut_match_set_name_funcs  #669 (line in Coconut source)
                        if _coconut_match_set_name_q is not _coconut_sentinel:  #669 (line in Coconut source)
                            q = _coconut_match_set_name_q  #669 (line in Coconut source)

                if _coconut_match_check_14:  #669 (line in Coconut source)

                        return _missing(funcs) + _missing(q)  #669 (line in Coconut source)

            if not _coconut_match_check_14:  #670 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_7 and (_coconut.isinstance(_coconut_match_args[0], _Alt)):  #670 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #670 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #670 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #670 (line in Coconut source)
                    if TYPE_CHECKING:  #670 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #670 (line in Coconut source)
                        a = _coconut_sentinel  #670 (line in Coconut source)
                        b = _coconut_sentinel  #670 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #670 (line in Coconut source)
                        _coconut_match_temp_142 = _coconut_match_args[0]  #670 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_142, _Alt):  #670 (line in Coconut source)
                            _coconut_match_temp_143 = _coconut_match_data_fields(_coconut_match_temp_142, _Alt, '_Alt', 2)  #670 (line in Coconut source)
                            if _coconut_match_temp_143 is not None:  #670 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_143[0]  #670 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_143[1]  #670 (line in Coconut source)
                                if not _coconut_match_kwargs:  #670 (line in Coconut source)
                                    _coconut_match_check_14 = True  #670 (line in Coconut source)
                    if _coconut_match_check_14:  #670 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #670 (line in Coconut source)
                            a = _coconut_match_set_name_a  #670 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #670 (line in Coconut source)
                            b = _coconut_match_set_name_b  #670 (line in Coconut source)

                if _coconut_match_check_14:  #670 (line in Coconut source)

                        return ["(" + " | ".join([" ".join(_missing(a)), " ".join(_missing(b))]) + ")",]  #670 (line in Coconut source)

            if not _coconut_match_check_14:  #671 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_7 and (_coconut.isinstance(_coconut_match_args[0], _Many)):  #671 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #671 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #671 (line in Coconut source)
                    if TYPE_CHECKING:  #671 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #671 (line in Coconut source)
                        q = _coconut_sentinel  #671 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #671 (line in Coconut source)
                        _coconut_match_temp_144 = _coconut_match_args[0]  #671 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_144, _Many):  #671 (line in Coconut source)
                            _coconut_match_temp_145 = _coconut_match_data_fields(_coconut_match_temp_144, _Many, '_Many', 4)  #671 (line in Coconut source)
                            if (_coconut_match_temp_145 is not None) and (_coconut_match_temp_145[3] is None):  #671 (line in Coconut source)
                                _coconut_match_set_name_q = _coconut_match_temp_145[0]  #671 (line in Coconut source)
                                if not _coconut_match_kwargs:  #671 (line in Coconut source)
                                    _coconut_match_check_14 = True  #671 (line in Coconut source)
                    if _coconut_match_check_14:  #671 (line in Coconut source)
                        if _coconut_match_set_name_q is not _coconut_sentinel:  #671 (line in Coconut source)
                            q = _coconut_match_set_name_q  #671 (line in Coconut source)

                if _coconut_match_check_14:  #671 (line in Coconut source)

                        return [" ".join(_missing(q)) + "...",]  #671 (line in Coconut source)

            if not _coconut_match_check_14:  #672 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_7 and (_coconut.isinstance(_coconut_match_args[0], _Many)):  #672 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #672 (line in Coconut source)
                    _coconut_match_set_name_current = _coconut_sentinel  #672 (line in Coconut source)
                    if TYPE_CHECKING:  #672 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #672 (line in Coconut source)
                        current = _coconut_sentinel  #672 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #672 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_match_args[0]  #672 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_146, _Many):  #672 (line in Coconut source)
                            _coconut_match_temp_147 = _coconut_match_data_fields(_coconut_match_temp_146, _Many, '_Many', 4)  #672 (line in Coconut source)
                            if _coconut_match_temp_147 is not None:  #672 (line in Coconut source)
                                _coconut_match_set_name_current = _coconut_match_temp_147[3]  #672 (line in Coconut source)
                                if not _coconut_match_kwargs:  #672 (line in Coconut source)
                                    _coconut_match_check_14 = True  #672 (line in Coconut source)
                    if _coconut_match_check_14:  #672 (line in Coconut source)
                        if _coconut_match_set_name_current is not _coconut_sentinel:  #672 (line in Coconut source)
                            current = _coconut_match_set_name_current  #672 (line in Coconut source)

                if _coconut_match_check_14:  #672 (line in Coconut source)

                        try:  #672 (line in Coconut source)
                            _coconut_tre_check_0 = _missing is _coconut_recursive_func_2  #672 (line in Coconut source)
                        except _coconut.NameError:  #672 (line in Coconut source)
                            _coconut_tre_check_0 = False  #672 (line in Coconut source)
                        if _coconut_tre_check_0:  #672 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(current)  #672 (line in Coconut source)
                            continue  #672 (line in Coconut source)
                        else:  #672 (line in Coconut source)
                            return _coconut_tail_call_of(_missing)(current)  #672 (line in Coconut source)


            if not _coconut_match_check_14:  #673 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #673 (line in Coconut source)
                if TYPE_CHECKING:  #673 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #673 (line in Coconut source)
                if _coconut_match_args_len == 1:  #673 (line in Coconut source)
                    if not _coconut_match_kwargs:  #673 (line in Coconut source)
                        _coconut_match_check_14 = True  #673 (line in Coconut source)

                if _coconut_match_check_14:  #673 (line in Coconut source)

                        return []  #673 (line in Coconut source)



            if _coconut_match_check_14 is False:  #663 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _missing:', _coconut_match_args)  #663 (line in Coconut source)
            return None  #663 (line in Coconut source)

    _coconut_recursive_func_2 = _missing  #663 (line in Coconut source)



if TYPE_CHECKING:  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    def _options(p: Parser) -> T.List[Option]:  #676 (line in Coconut source)
        """The options of a parser, in order (leaving out internal ones)."""  #676 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #676 (line in Coconut source)
else:  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    @_coconut_mark_as_match  #677 (line in Coconut source)
    def _options(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #676 (line in Coconut source)
        """The options of a parser, in order (leaving out internal ones)."""  #676 (line in Coconut source)
        def _coconut_mock_3(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #676 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #676 (line in Coconut source)
        while True:  #676 (line in Coconut source)

            _coconut_match_check_15 = False  # type: _coconut.bool  #676 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #676 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #676 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #676 (line in Coconut source)
            if TYPE_CHECKING:  #676 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #676 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #676 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #676 (line in Coconut source)
            if not _coconut_match_check_15:  #679 (line in Coconut source)
                if not TYPE_CHECKING:  #679 (line in Coconut source)
                    _coconut_case_fact_8 = (_coconut_match_args_len == 1)  #679 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_8 and (_coconut.isinstance(_coconut_match_args[0], _Opt)):  #679 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #679 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_sentinel  #679 (line in Coconut source)
                    if TYPE_CHECKING:  #679 (line in Coconut source)
                        o = _coconut_sentinel  #679 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #679 (line in Coconut source)
                        _coconut_match_temp_148 = _coconut_match_args[0]  #679 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_148, _Opt):  #679 (line in Coconut source)
                            _coconut_match_temp_149 = _coconut_match_data_fields(_coconut_match_temp_148, _Opt, '_Opt', 1)  #679 (line in Coconut source)
                            if _coconut_match_temp_149 is not None:  #679 (line in Coconut source)
                                _coconut_match_set_name_o = _coconut_match_temp_149[0]  #679 (line in Coconut source)
                                if not _coconut_match_kwargs:  #679 (line in Coconut source)
                                    _coconut_match_check_15 = True  #679 (line in Coconut source)
                    if _coconut_match_check_15:  #679 (line in Coconut source)
                        if _coconut_match_set_name_o is not _coconut_sentinel:  #679 (line in Coconut source)
                            o = _coconut_match_set_name_o  #679 (line in Coconut source)
                    if _coconut_match_check_15 and not (o.props.get("internal", False)):  #679 (line in Coconut source)
                        _coconut_match_check_15 = False  #679 (line in Coconut source)

                if _coconut_match_check_15:  #679 (line in Coconut source)

                        if TYPE_CHECKING:  #679 (line in Coconut source)
                            assert o.props.get("internal", False)  #679 (line in Coconut source)
                        return []  #679 (line in Coconut source)

            if not _coconut_match_check_15:  #680 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_8 and (_coconut.isinstance(_coconut_match_args[0], _Opt)):  #680 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #680 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_sentinel  #680 (line in Coconut source)
                    if TYPE_CHECKING:  #680 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #680 (line in Coconut source)
                        o = _coconut_sentinel  #680 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #680 (line in Coconut source)
                        _coconut_match_temp_150 = _coconut_match_args[0]  #680 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_150, _Opt):  #680 (line in Coconut source)
                            _coconut_match_temp_151 = _coconut_match_data_fields(_coconut_match_temp_150, _Opt, '_Opt', 1)  #680 (line in Coconut source)
                            if _coconut_match_temp_151 is not None:  #680 (line in Coconut source)
                                _coconut_match_set_name_o = _coconut_match_temp_151[0]  #680 (line in Coconut source)
                                if not _coconut_match_kwargs:  #680 (line in Coconut source)
                                    _coconut_match_check_15 = True  #680 (line in Coconut source)
                    if _coconut_match_check_15:  #680 (line in Coconut source)
                        if _coconut_match_set_name_o is not _coconut_sentinel:  #680 (line in Coconut source)
                            o = _coconut_match_set_name_o  #680 (line in Coconut source)

                if _coconut_match_check_15:  #680 (line in Coconut source)

                        return [o,]  #680 (line in Coconut source)

            if not _coconut_match_check_15:  #681 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_8 and (_coconut.isinstance(_coconut_match_args[0], _Map)):  #681 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #681 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #681 (line in Coconut source)
                    if TYPE_CHECKING:  #681 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #681 (line in Coconut source)
                        q = _coconut_sentinel  #681 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #681 (line in Coconut source)
                        _coconut_match_temp_152 = _coconut_match_args[0]  #681 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_152, _Map):  #681 (line in Coconut source)
                            _coconut_match_temp_153 = _coconut_match_data_fields(_coconut_match_temp_152, _Map, '_Map', 2)  #681 (line in Coconut source)
                            if _coconut_match_temp_153 is not None:  #681 (line in Coconut source)
                                _coconut_match_set_name_q = _coconut_match_temp_153[1]  #681 (line in Coconut source)
                                if not _coconut_match_kwargs:  #681 (line in Coconut source)
                                    _coconut_match_check_15 = True  #681 (line in Coconut source)
                    if _coconut_match_check_15:  #681 (line in Coconut source)
                        if _coconut_match_set_name_q is not _coconut_sentinel:  #681 (line in Coconut source)
                            q = _coconut_match_set_name_q  #681 (line in Coconut source)

                if _coconut_match_check_15:  #681 (line in Coconut source)

                        try:  #681 (line in Coconut source)
                            _coconut_tre_check_0 = _options is _coconut_recursive_func_3  #681 (line in Coconut source)
                        except _coconut.NameError:  #681 (line in Coconut source)
                            _coconut_tre_check_0 = False  #681 (line in Coconut source)
                        if _coconut_tre_check_0:  #681 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(q)  #681 (line in Coconut source)
                            continue  #681 (line in Coconut source)
                        else:  #681 (line in Coconut source)
                            return _coconut_tail_call_of(_options)(q)  #681 (line in Coconut source)


            if not _coconut_match_check_15:  #682 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_8 and (_coconut.isinstance(_coconut_match_args[0], _Ap)):  #682 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #682 (line in Coconut source)
                    _coconut_match_set_name_funcs = _coconut_sentinel  #682 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #682 (line in Coconut source)
                    if TYPE_CHECKING:  #682 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #682 (line in Coconut source)
                        funcs = _coconut_sentinel  #682 (line in Coconut source)
                        q = _coconut_sentinel  #682 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #682 (line in Coconut source)
                        _coconut_match_temp_154 = _coconut_match_args[0]  #682 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_154, _Ap):  #682 (line in Coconut source)
                            _coconut_match_temp_155 = _coconut_match_data_fields(_coconut_match_temp_154, _Ap, '_Ap', 2)  #682 (line in Coconut source)
                            if _coconut_match_temp_155 is not None:  #682 (line in Coconut source)
                                _coconut_match_set_name_funcs = _coconut_match_temp_155[0]  #682 (line in Coconut source)
                                _coconut_match_set_name_q = _coconut_match_temp_155[1]  #682 (line in Coconut source)
                                if not _coconut_match_kwargs:  #682 (line in Coconut source)
                                    _coconut_match_check_15 = True  #682 (line in Coconut source)
                    if _coconut_match_check_15:  #682 (line in Coconut source)
                        if _coconut_match_set_name_funcs is not _coconut_sentinel:  #682 (line in Coconut source)
                            funcs = _coconut_match_set_name_funcs  #682 (line in Coconut source)
                        if _coconut_match_set_name_q is not _coconut_sentinel:  #682 (line in Coconut source)
                            q = _coconut_match_set_name_q  #682 (line in Coconut source)

                if _coconut_match_check_15:  #682 (line in Coconut source)

                        return _options(funcs) + _options(q)  #682 (line in Coconut source)

            if not _coconut_match_check_15:  #683 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_8 and (_coconut.isinstance(_coconut_match_args[0], _Alt)):  #683 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #683 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #683 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #683 (line in Coconut source)
                    if TYPE_CHECKING:  #683 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #683 (line in Coconut source)
                        a = _coconut_sentinel  #683 (line in Coconut source)
                        b = _coconut_sentinel  #683 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #683 (line in Coconut source)
                        _coconut_match_temp_156 = _coconut_match_args[0]  #683 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_156, _Alt):  #683 (line in Coconut source)
                            _coconut_match_temp_157 = _coconut_match_data_fields(_coconut_match_temp_156, _Alt, '_Alt', 2)  #683 (line in Coconut source)
                            if _coconut_match_temp_157 is not None:  #683 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_157[0]  #683 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_157[1]  #683 (line in Coconut source)
                                if not _coconut_match_kwargs:  #683 (line in Coconut source)
                                    _coconut_match_check_15 = True  #683 (line in Coconut source)
                    if _coconut_match_check_15:  #683 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #683 (line in Coconut source)
                            a = _coconut_match_set_name_a  #683 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #683 (line in Coconut source)
                            b = _coconut_match_set_name_b  #683 (line in Coconut source)

                if _coconut_match_check_15:  #683 (line in Coconut source)

                        return _options(a) + _options(b)  #683 (line in Coconut source)

            if not _coconut_match_check_15:  #684 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_8 and (_coconut.isinstance(_coconut_match_args[0], _Many)):  #684 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #684 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #684 (line in Coconut source)
                    if TYPE_CHECKING:  #684 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #684 (line in Coconut source)
                        q = _coconut_sentinel  #684 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #684 (line in Coconut source)
                        _coconut_match_temp_158 = _coconut_match_args[0]  #684 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_158, _Many):  #684 (line in Coconut source)
                            _coconut_match_temp_159 = _coconut_match_data_fields(_coconut_match_temp_158, _Many, '_Many', 4)  #684 (line in Coconut source)
                            if _coconut_match_temp_159 is not None:  #684 (line in Coconut source)
                                _coconut_match_set_name_q = _coconut_match_temp_159[0]  #684 (line in Coconut source)
                                if not _coconut_match_kwargs:  #684 (line in Coconut source)
                                    _coconut_match_check_15 = True  #684 (line in Coconut source)
                    if _coconut_match_check_15:  #684 (line in Coconut source)
                        if _coconut_match_set_name_q is not _coconut_sentinel:  #684 (line in Coconut source)
                            q = _coconut_match_set_name_q  #684 (line in Coconut source)

                if _coconut_match_check_15:  #684 (line in Coconut source)

                        try:  #684 (line in Coconut source)
                            _coconut_tre_check_0 = _options is _coconut_recursive_func_3  #684 (line in Coconut source)
                        except _coconut.NameError:  #684 (line in Coconut source)
                            _coconut_tre_check_0 = False  #684 (line in Coconut source)
                        if _coconut_tre_check_0:  #684 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(q)  #684 (line in Coconut source)
                            continue  #684 (line in Coconut source)
                        else:  #684 (line in Coconut source)
                            return _coconut_tail_call_of(_options)(q)  #684 (line in Coconut source)


            if not _coconut_match_check_15:  #685 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #685 (line in Coconut source)
                if TYPE_CHECKING:  #685 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #685 (line in Coconut source)
                if _coconut_match_args_len == 1:  #685 (line in Coconut source)
                    if not _coconut_match_kwargs:  #685 (line in Coconut source)
                        _coconut_match_check_15 = True  #685 (line in Coconut source)

                if _coconut_match_check_15:  #685 (line in Coconut source)

                        return []  #685 (line in Coconut source)



            if _coconut_match_check_15 is False:  #676 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _options:', _coconut_match_args)  #676 (line in Coconut source)
            return None  #676 (line in Coconut source)

    _coconut_recursive_func_3 = _options  #676 (line in Coconut source)



@_coconut_tco  #688 (line in Coconut source)
def _row(left: str, right: str) -> str:  #688 (line in Coconut source)
    """A line of the option list: the option in a column 24 wide, then its help."""  #689 (line in Coconut source)
    if len(left) <= 24:  #690 (line in Coconut source)
        return _coconut_tail_call_of("  {_coconut_format_0:<24} {_coconut_format_1}".format(_coconut_format_0=(left), _coconut_format_1=(right)).rstrip)()  #690 (line in Coconut source)
    return _coconut_tail_call_of("  {_coconut_format_0}\n  {_coconut_format_1:<24} {_coconut_format_2}".format(_coconut_format_0=(left), _coconut_format_1=(''), _coconut_format_2=(right)).rstrip)()  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #688 (line in Coconut source)


if TYPE_CHECKING:  #693 (line in Coconut source)
    def _option_row(o: Option) -> T.List[str]:  #693 (line in Coconut source)
        """An option's line in the help text, if it has one."""  #693 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #693 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(o: Option) -> None:  #693 (line in Coconut source)
        if _coconut.isinstance(o, Option):  #693 (line in Coconut source)
            pass  #693 (line in Coconut source)
        else:  #693 (line in Coconut source)
            _coconut.match_must_be_total(o)  #693 (line in Coconut source)

else:  #693 (line in Coconut source)
    @_coconut_mark_as_match  #693 (line in Coconut source)
    def _option_row(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #693 (line in Coconut source)
        """An option's line in the help text, if it has one."""  #693 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #693 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #693 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #693 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #693 (line in Coconut source)
        if TYPE_CHECKING:  #693 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #693 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #693 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #693 (line in Coconut source)
        if not _coconut_match_check_16:  #696 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Option)):  #696 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #696 (line in Coconut source)
                if _coconut_match_args_len == 1:  #696 (line in Coconut source)
                    _coconut_match_temp_160 = _coconut_match_args[0]  #696 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_160, Option):  #696 (line in Coconut source)
                        _coconut_match_temp_161 = _coconut_match_data_fields(_coconut_match_temp_160, Option, 'Option', 3)  #696 (line in Coconut source)
                        if _coconut_match_temp_161 is not None:  #696 (line in Coconut source)
                            _coconut_match_temp_162 = _coconut_match_temp_161[0]  #696 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_162, _CmdR):  #696 (line in Coconut source)
                                _coconut_match_temp_163 = _coconut_match_data_fields(_coconut_match_temp_162, _CmdR, '_CmdR', 1)  #696 (line in Coconut source)
                                if _coconut_match_temp_163 is not None:  #696 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #696 (line in Coconut source)
                                        _coconut_match_check_16 = True  #696 (line in Coconut source)

            if _coconut_match_check_16:  #696 (line in Coconut source)

                    return []  #696 (line in Coconut source)

        if not _coconut_match_check_16:  #697 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Option)):  #697 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #697 (line in Coconut source)
                _coconut_match_set_name_props = _coconut_sentinel  #697 (line in Coconut source)
                if TYPE_CHECKING:  #697 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #697 (line in Coconut source)
                    props = _coconut_sentinel  #697 (line in Coconut source)
                if _coconut_match_args_len == 1:  #697 (line in Coconut source)
                    _coconut_match_temp_164 = _coconut_match_args[0]  #697 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_164, Option):  #697 (line in Coconut source)
                        _coconut_match_temp_165 = _coconut_match_data_fields(_coconut_match_temp_164, Option, 'Option', 3)  #697 (line in Coconut source)
                        if _coconut_match_temp_165 is not None:  #697 (line in Coconut source)
                            _coconut_match_temp_166 = _coconut_match_temp_165[0]  #697 (line in Coconut source)
                            _coconut_match_set_name_props = _coconut_match_temp_165[2]  #697 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_166, _ArgR):  #697 (line in Coconut source)
                                _coconut_match_temp_167 = _coconut_match_data_fields(_coconut_match_temp_166, _ArgR, '_ArgR', 1)  #697 (line in Coconut source)
                                if _coconut_match_temp_167 is not None:  #697 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #697 (line in Coconut source)
                                        _coconut_match_check_16 = True  #697 (line in Coconut source)
                if _coconut_match_check_16:  #697 (line in Coconut source)
                    if _coconut_match_set_name_props is not _coconut_sentinel:  #697 (line in Coconut source)
                        props = _coconut_match_set_name_props  #697 (line in Coconut source)
                if _coconut_match_check_16 and not ("help" not in props):  #697 (line in Coconut source)
                    _coconut_match_check_16 = False  #697 (line in Coconut source)

            if _coconut_match_check_16:  #697 (line in Coconut source)

                    if TYPE_CHECKING:  #697 (line in Coconut source)
                        assert "help" not in props  #697 (line in Coconut source)
                    return []  #697 (line in Coconut source)

        if not _coconut_match_check_16:  #698 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #698 (line in Coconut source)
            _coconut_match_set_name_o = _coconut_sentinel  #698 (line in Coconut source)
            _coconut_match_set_name_props = _coconut_sentinel  #698 (line in Coconut source)
            if TYPE_CHECKING:  #698 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #698 (line in Coconut source)
                o = _coconut_sentinel  #698 (line in Coconut source)
                props = _coconut_sentinel  #698 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("o" in _coconut_match_kwargs)):  #698 (line in Coconut source)
                _coconut_match_temp_168 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("o")  #698 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_168, Option):  #698 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_match_temp_168  #698 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_match_data_fields(_coconut_match_temp_168, Option, 'Option', 3)  #698 (line in Coconut source)
                    if _coconut_match_temp_169 is not None:  #698 (line in Coconut source)
                        _coconut_match_temp_170 = _coconut_match_temp_169[0]  #698 (line in Coconut source)
                        _coconut_match_set_name_props = _coconut_match_temp_169[2]  #698 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_170, _ArgR):  #698 (line in Coconut source)
                            _coconut_match_temp_171 = _coconut_match_data_fields(_coconut_match_temp_170, _ArgR, '_ArgR', 1)  #698 (line in Coconut source)
                            if _coconut_match_temp_171 is not None:  #698 (line in Coconut source)
                                if not _coconut_match_kwargs:  #698 (line in Coconut source)
                                    _coconut_match_check_16 = True  #698 (line in Coconut source)
            if _coconut_match_check_16:  #698 (line in Coconut source)
                if _coconut_match_set_name_o is not _coconut_sentinel:  #698 (line in Coconut source)
                    o = _coconut_match_set_name_o  #698 (line in Coconut source)
                if _coconut_match_set_name_props is not _coconut_sentinel:  #698 (line in Coconut source)
                    props = _coconut_match_set_name_props  #698 (line in Coconut source)

            if _coconut_match_check_16:  #698 (line in Coconut source)

                    return [_row(_metavar(o), props["help"]),]  #698 (line in Coconut source)

        if not _coconut_match_check_16:  #699 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #699 (line in Coconut source)
            _coconut_match_set_name_o = _coconut_sentinel  #699 (line in Coconut source)
            _coconut_match_set_name_props = _coconut_sentinel  #699 (line in Coconut source)
            if TYPE_CHECKING:  #699 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #699 (line in Coconut source)
                o = _coconut_sentinel  #699 (line in Coconut source)
                props = _coconut_sentinel  #699 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("o" in _coconut_match_kwargs)):  #699 (line in Coconut source)
                _coconut_match_temp_172 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("o")  #699 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_172, Option):  #699 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_match_temp_172  #699 (line in Coconut source)
                    _coconut_match_temp_173 = _coconut_match_data_fields(_coconut_match_temp_172, Option, 'Option', 3)  #699 (line in Coconut source)
                    if _coconut_match_temp_173 is not None:  #699 (line in Coconut source)
                        _coconut_match_set_name_props = _coconut_match_temp_173[2]  #699 (line in Coconut source)
                        if not _coconut_match_kwargs:  #699 (line in Coconut source)
                            _coconut_match_check_16 = True  #699 (line in Coconut source)
            if _coconut_match_check_16:  #699 (line in Coconut source)
                if _coconut_match_set_name_o is not _coconut_sentinel:  #699 (line in Coconut source)
                    o = _coconut_match_set_name_o  #699 (line in Coconut source)
                if _coconut_match_set_name_props is not _coconut_sentinel:  #699 (line in Coconut source)
                    props = _coconut_match_set_name_props  #699 (line in Coconut source)

            if _coconut_match_check_16:  #699 (line in Coconut source)

                    return [_row(",".join(_option_names(o)) + (" " + _metavar(o) if _metavar(o) else ""), _help_with_default(props)),]  #699 (line in Coconut source)



        if _coconut_match_check_16 is False:  #693 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _option_row:', _coconut_match_args)  #693 (line in Coconut source)




def _help_with_default(props: T.Mapping[str, T.Any]) -> str:  #704 (line in Coconut source)
    return " ".join(filter(None, [props.get("help", ""), "(default: {_coconut_format_0})".format(_coconut_format_0=(props['show_default'](props['value']))) if "show_default" in props and "value" in props else ""]))  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_help_with_default)  #704 (line in Coconut source)


def _help_text(parser_info: ParserInfo, prog: str) -> str:  #716 (line in Coconut source)
    p = parser_info.props  #717 (line in Coconut source)
    opts = _options(parser_info.parser)  #718 (line in Coconut source)
    option_rows = [row for o in opts for row in _option_row(o)]  #719 (line in Coconut source)
    command_rows = [_row(name, sub.props.get("progDesc", "")) for o in opts if (isinstance)(o.reader, _CmdR) for name, sub in o.reader.commands]  #720 (line in Coconut source)
    full = not p.get("brief", False)  #726 (line in Coconut source)
    sections = [p.get("header", ""), " ".join(filter(None, ["Usage:", prog, _usage(parser_info.parser)])), "  " + p["progDesc"] if full and "progDesc" in p else "", "\n".join(["Available options:",] + option_rows) if full and option_rows else "", "\n".join(["Available commands:",] + command_rows) if full and command_rows else "", p.get("footer", "")]  #727 (line in Coconut source)
    return "\n\n".join(filter(None, sections))  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_help_text)  #716 (line in Coconut source)


def renderFailure(failure: ParserFailure, progn: str) -> (_coconut.typing.Tuple[str, ExitCode]):  #738 (line in Coconut source)
    """
    renderFailure :: ParserFailure ParserHelp -> String -> (String, ExitCode)
    -- the text to print (the help, an error with the usage line, or an
    --  info option's text) and the exit code
    """  #743 (line in Coconut source)
    _coconut_where_prog_0 = " ".join((progn,) + failure.commands)  #745 (line in Coconut source)
    _coconut_where_usage_0 = " ".join(filter(None, ["Usage:", _coconut_where_prog_0, _usage(failure.info.parser)]))  #746 (line in Coconut source)
    _coconut_where_text_0 = (_help_text(failure.info, _coconut_where_prog_0) if failure.kind == "help" else failure.message if failure.kind == "info" else failure.message + "\n\n" + (_help_text(failure.info, _coconut_where_prog_0) if failure.full_help else _coconut_where_usage_0))  #747 (line in Coconut source)


    return (_coconut_where_text_0, ExitSuccess() if failure.code == 0 else ExitFailure(failure.code))  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderFailure)  #738 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #744 (line in Coconut source)

@_coconut_tco  #744 (line in Coconut source)
def handleParseResult(result: ParserResult[_coconut_typevar_A_13]) -> IO[_coconut_typevar_A_13]:  #754 (line in Coconut source)
    """
    handleParseResult :: ParserResult a -> IO a
    -- the value, or prints the help or error (to stdout for --help, stderr
    --  for errors) and exits
    """  #759 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _handle(result))  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleParseResult)  #754 (line in Coconut source)


if TYPE_CHECKING:  #763 (line in Coconut source)
    @_coconut_tco  #763 (line in Coconut source)
    def _handle(result: ParserResult) -> T.Any:  #763 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #763 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(result: ParserResult) -> None:  #763 (line in Coconut source)
        if _coconut.isinstance(result, Success) or _coconut.isinstance(result, Failure):  #763 (line in Coconut source)
            pass  #763 (line in Coconut source)
        else:  #763 (line in Coconut source)
            _coconut.match_must_be_total(result)  #763 (line in Coconut source)

else:  #763 (line in Coconut source)
    @_coconut_tco  #763 (line in Coconut source)
    @_coconut_mark_as_match  #764 (line in Coconut source)
    def _handle(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #763 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #763 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #763 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #763 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #763 (line in Coconut source)
        if TYPE_CHECKING:  #763 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #763 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #763 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #763 (line in Coconut source)
        if not _coconut_match_check_17:  #765 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Success)):  #765 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #765 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #765 (line in Coconut source)
                if TYPE_CHECKING:  #765 (line in Coconut source)
                    x = _coconut_sentinel  #765 (line in Coconut source)
                if _coconut_match_args_len == 1:  #765 (line in Coconut source)
                    _coconut_match_temp_174 = _coconut_match_args[0]  #765 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_174, Success):  #765 (line in Coconut source)
                        _coconut_match_temp_175 = _coconut_match_data_fields(_coconut_match_temp_174, Success, 'Success', 1)  #765 (line in Coconut source)
                        if _coconut_match_temp_175 is not None:  #765 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_175[0]  #765 (line in Coconut source)
                            if not _coconut_match_kwargs:  #765 (line in Coconut source)
                                _coconut_match_check_17 = True  #765 (line in Coconut source)
                if _coconut_match_check_17:  #765 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #765 (line in Coconut source)
                        x = _coconut_match_set_name_x  #765 (line in Coconut source)

            if _coconut_match_check_17:  #765 (line in Coconut source)

                    return x  #765 (line in Coconut source)

        if not _coconut_match_check_17:  #766 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Failure)):  #766 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #766 (line in Coconut source)
                _coconut_match_set_name_failure = _coconut_sentinel  #766 (line in Coconut source)
                if TYPE_CHECKING:  #766 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #766 (line in Coconut source)
                    failure = _coconut_sentinel  #766 (line in Coconut source)
                if _coconut_match_args_len == 1:  #766 (line in Coconut source)
                    _coconut_match_temp_176 = _coconut_match_args[0]  #766 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_176, Failure):  #766 (line in Coconut source)
                        _coconut_match_temp_177 = _coconut_match_data_fields(_coconut_match_temp_176, Failure, 'Failure', 1)  #766 (line in Coconut source)
                        if _coconut_match_temp_177 is not None:  #766 (line in Coconut source)
                            _coconut_match_set_name_failure = _coconut_match_temp_177[0]  #766 (line in Coconut source)
                            if not _coconut_match_kwargs:  #766 (line in Coconut source)
                                _coconut_match_check_17 = True  #766 (line in Coconut source)
                if _coconut_match_check_17:  #766 (line in Coconut source)
                    if _coconut_match_set_name_failure is not _coconut_sentinel:  #766 (line in Coconut source)
                        failure = _coconut_match_set_name_failure  #766 (line in Coconut source)

            if _coconut_match_check_17:  #766 (line in Coconut source)

                    text, code = renderFailure(failure, unIO(getProgName))  #767 (line in Coconut source)
                    print(text, file=_sys.stdout if (isinstance)(code, ExitSuccess) else _sys.stderr)  #768 (line in Coconut source)
                    return _coconut_tail_call_of(unIO)(exitWith(code))  #769 (line in Coconut source)



        if _coconut_match_check_17 is False:  #763 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle:', _coconut_match_args)  #763 (line in Coconut source)




_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #772 (line in Coconut source)

@_coconut_tco  #772 (line in Coconut source)
def customExecParser(parser_prefs: ParserPrefs, parser_info: ParserInfo[_coconut_typevar_A_14]) -> IO[_coconut_typevar_A_14]:  #772 (line in Coconut source)
    """
    customExecParser :: ParserPrefs -> ParserInfo a -> IO a
    """  #775 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (_handle)((execParserPure)(parser_prefs, parser_info, unIO(getArgs))))  #776 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customExecParser)  #772 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #779 (line in Coconut source)

@_coconut_tco  #779 (line in Coconut source)
def execParser(parser_info: ParserInfo[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #779 (line in Coconut source)
    """
    execParser :: ParserInfo a -> IO a
    -- parses the program's arguments, or prints the help or an error and exits
    """  #783 (line in Coconut source)
    return _coconut_tail_call_of(customExecParser)(defaultPrefs, parser_info)  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execParser)  #779 (line in Coconut source)


__all__ = ["ReadM", "str_", "auto", "eitherReader", "maybeReader", "readerError", "Mod", "long", "short", "metavar", "help", "value", "showDefault", "showDefaultWith", "hidden", "internal", "command", "progDesc", "header", "footer", "failureCode", "fullDesc", "briefDesc", "showHelpOnError", "showHelpOnEmpty", "Option", "Parser", "option", "strOption", "flag", "flag_", "switch", "argument", "strArgument", "subparser", "hsubparser", "infoOption", "simpleVersioner", "helper", "ParserInfo", "info", "ParserPrefs", "prefs", "defaultPrefs", "ParserFailure", "ParserResult", "Success", "Failure", "getParseResult", "execParserPure", "renderFailure", "handleParseResult", "customExecParser", "execParser", "many", "some", "optional"]  #787 (line in Coconut source)
