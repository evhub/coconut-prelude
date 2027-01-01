#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x15791bc2

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Alex/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
Text.Alex: makes lexers from regular expressions, as Haskell's Alex does. Each
rule is a pattern and what to do with the characters that it matches, and the
one that matches the most is used, or the first of a few that match as many:

    tokens = lexer(r'''
        $digit = 0-9                          -- digits
        $alpha = [a-zA-Z]                     -- alphabetic characters
    ''', [
        (r"$white+", None),                   -- (nothing is done with these)
        (r'"--".*', None),
        (r"let", _ => Let()),
        (r"$digit+", s => Int(int(s))),
        (r"[\=\+\-\*\/\(\)]", Sym),
        (r"$alpha [$alpha $digit \_ \']*", Var),
    ])
    alexScanTokens(tokens, "let x = 12")      # [Let(), Var("x"), Sym("="), Int(12)]

A $name is a set of characters, and a @name any pattern; the first part of a
lexer defines them. A pattern can be

    abc  "a b"  \n  \x41         these characters
    $name  [a-z \_]  [^a-z]      one of a set (~ and ^ never mean a newline)
    .  $white  $printable        anything but a newline, a space, or anything visible
    $alpha # [aeiou]             one of a set, but not of another one
    @name  ( ... )  ()           a pattern, or nothing at all
    p*  p+  p?  p{2}  p{2,}  p{2,5}  p q  p | q

and a rule can also say what's around it:

    ^ p    $alpha ^ p            only at the start of a line, or after one of a set
    p $    p / q                 only before the end of a line, or before q
    p / {name}                   only if a function that's given to lexer says so

Spaces in patterns mean nothing, and nor does what's after --. Everything else
that isn't a letter or a digit should have a backslash before it.

A rule that begins with <code> or <one, other> is only used in those states,
and state("code", rules) is a few of them. The state at the start is "0".

What the actions are given is up to the function that runs the lexer:

    alexScanTokens(lexer, text)          str -> token
    alexScanPosnTokens(lexer, text)      (AlexPosn, str) -> token
    alexGScan(lexer, stop, state, text)  (AlexPosn, str, str, int, next, (code, state)) -> result
    runAlex(lexer, text, action)         (AlexInput, int) -> Alex[token]

Alex is a monad, for lexers with states: skip and begin("code") are actions
that go on to the next token, and alexMonadScan is the next one. Any other
kind can be made with alexScan, the function that they all use. The text can
be bytes too, whose parts are then given to the actions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #54 (line in Coconut source)
    import typing as T  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    try:  #54 (line in Coconut source)
        T = _coconut.typing  #54 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #54 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #54 (line in Coconut source)

from prelude.base.deriving import Ord  #56 (line in Coconut source)
from prelude.base.deriving import deriving  #56 (line in Coconut source)
from prelude.base.types import Either  #57 (line in Coconut source)
from prelude.base.types import Left  #57 (line in Coconut source)
from prelude.base.types import Right  #57 (line in Coconut source)
from prelude.base.types import Unit  #57 (line in Coconut source)
from prelude.base.types import error  #57 (line in Coconut source)
from prelude.base.types import maybe  #57 (line in Coconut source)
from prelude.base.classes import asTypeOf  #58 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #59 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #60 (line in Coconut source)
from prelude.Control.Monad.Trans.State import get  #60 (line in Coconut source)
from prelude.Control.Monad.Trans.State import gets  #60 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #60 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #60 (line in Coconut source)
from prelude.Text.Alex.Automaton import Accept  #61 (line in Coconut source)
from prelude.Text.Alex.Automaton import DFA  #61 (line in Coconut source)
from prelude.Text.Alex.Automaton import State  #61 (line in Coconut source)
from prelude.Text.Alex.Automaton import toDFA  #61 (line in Coconut source)
from prelude.Text.Alex.Syntax import Eps  #62 (line in Coconut source)
from prelude.Text.Alex.Syntax import nullable  #62 (line in Coconut source)
from prelude.Text.Alex.Syntax import readMacros  #62 (line in Coconut source)
from prelude.Text.Alex.Syntax import readPattern  #62 (line in Coconut source)
from prelude.Text.Alex.Syntax import shown  #62 (line in Coconut source)


# Where things are:


@deriving(Ord)  #68 (line in Coconut source)
class AlexPosn(_coconut.NamedTuple("AlexPosn", [("offset", 'int'), ("line", 'int'), ("column", 'int')])):  #69 (line in Coconut source)
    """
    data AlexPosn = AlexPn Int Int Int
    -- how many characters come before it, its line, and its column, which
    --  both begin with 1
    """  #74 (line in Coconut source)


    #: alexStartPos :: AlexPosn
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('offset', 'line', 'column')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        offset: int  #69 (line in Coconut source)
        line: int  #69 (line in Coconut source)
        column: int  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset, line, column,) = _coconut.data_field_getters(3)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset', 'line', 'column'))  #69 (line in Coconut source)

alexStartPos = AlexPosn(0, 1, 1)  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def alexMove(pos: AlexPosn, text: str, tab: int=8) -> AlexPosn:  #81 (line in Coconut source)
    """
    alexMove :: AlexPosn -> Char -> AlexPosn
    -- the place after some text. A tab goes to the next column that's one
    --  more than a multiple of tab
    """  #86 (line in Coconut source)
    _coconut_where_last_0 = text[text.rfind("\n") + 1:]  #88 (line in Coconut source)
    _coconut_where_start_0 = pos.column if "\n" not in text else 1  #89 (line in Coconut source)
    _coconut_where_column_0 = _coconut_where_start_0 + len(_coconut_where_last_0) if "\t" not in _coconut_where_last_0 else reduce(  #90 (line in Coconut source)
        lambda at, c: at + tab - (at - 1) % tab if c == "\t" else at + 1, _coconut_where_last_0, _coconut_where_start_0)  #91 (line in Coconut source)


    return _coconut_tail_call_of(AlexPosn)(pos.offset + len(text), pos.line + text.count("\n"), _coconut_where_column_0)  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexMove)  #81 (line in Coconut source)


class AlexInput(_coconut.NamedTuple("AlexInput", [("pos", 'AlexPosn'), ("previous", 'str'), ("text", 'str')])):  #95 (line in Coconut source)
    """
    type AlexInput = (AlexPosn, Char, [Byte], String)
    -- what's still to be read is text[pos.offset:], and previous is the
    --  character before it, or a newline at the start
    """  #104 (line in Coconut source)

    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('pos', 'previous', 'text')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        pos: AlexPosn  #95 (line in Coconut source)
        previous: str  #95 (line in Coconut source)
        text: str  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos, previous, text,) = _coconut.data_field_getters(3)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

    def take(self, n: int) -> str:  #106 (line in Coconut source)
        """The next n characters."""  #107 (line in Coconut source)
        return self.text[self.pos.offset:self.pos.offset + n]  #108 (line in Coconut source)


    #: alexInputPrevChar :: AlexInput -> Char

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pos', 'previous', 'text'))  #108 (line in Coconut source)

alexInputPrevChar: _coconut.typing.Callable[[AlexInput], str] = ((lambda _coconut_obj: _coconut_obj.previous) if TYPE_CHECKING else _coconut.operator.attrgetter("previous"))  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


def alexStart(text: str) -> AlexInput:  #115 (line in Coconut source)
    """
    -- all of a text
    """  #118 (line in Coconut source)
    return AlexInput(alexStartPos, "\n", text)  #119 (line in Coconut source)


# Lexers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexStart)  #115 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    Predicate = _coconut.TypeAliasType("Predicate", '_coconut.typing.Callable[[T.Any, AlexInput, int, AlexInput], bool]')  # type: _coconut.typing.TypeAlias  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    Predicate = _coconut_type_alias('Predicate', '_coconut.typing.Callable[[T.Any, AlexInput, int, AlexInput], bool]', _coconut.globals())  #125 (line in Coconut source)



class _Steps(dict):  #128 (line in Coconut source)
    """What state comes after a state for each character, worked out once it's needed."""  #129 (line in Coconut source)

    def __init__(self, dfa: DFA, state: State):  #131 (line in Coconut source)
        super().__init__()  #132 (line in Coconut source)
        self.dfa = dfa  # NOQA (its own attribute)  #133 (line in Coconut source)
        self.state = state  # NOQA (its own attribute)  #134 (line in Coconut source)


    def __missing__(self, c: str) -> int:  #136 (line in Coconut source)
        found = self.state.steps.get(self.dfa.classOf(c), -1)  #137 (line in Coconut source)
        self[c] = found  # NOQA (remembered for the next time)  #138 (line in Coconut source)
        return found  #139 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #139 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #139 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #142 (line in Coconut source)
if TYPE_CHECKING:  #142 (line in Coconut source)
    class _coconut_data_fields_Lexer(_coconut.typing.Tuple['T.Any', 'DFA', '_coconut.typing.Sequence[T.Mapping[str, int]]', 'T.Mapping[str, Predicate]', 'int', '_coconut.typing.Sequence[str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #142 (line in Coconut source)
        __match_args__ = ('rules', 'dfa', 'steps', 'tests', 'tab', 'warnings')  #142 (line in Coconut source)
        def __new__(cls,  #142 (line in Coconut source)
            rules: 'T.Any',  #143 (line in Coconut source)
            dfa: 'DFA',  #144 (line in Coconut source)
            steps: '_coconut.typing.Sequence[T.Mapping[str, int]]',  #145 (line in Coconut source)
            tests: 'T.Mapping[str, Predicate]',  #146 (line in Coconut source)
            tab: 'int',  #147 (line in Coconut source)
            warnings: '_coconut.typing.Sequence[str]') -> 'Lexer[_coconut.typing.Any]':  #148 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def rules(self) -> 'T.Any':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def dfa(self) -> 'DFA':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def steps(self) -> '_coconut.typing.Sequence[T.Mapping[str, int]]':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def tests(self) -> 'T.Mapping[str, Predicate]':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def tab(self) -> 'int':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def warnings(self) -> '_coconut.typing.Sequence[str]':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    class _coconut_data_fields_Lexer(_coconut.NamedTuple("Lexer", [("rules", 'T.Any'), ("dfa", 'DFA'), ("steps", '_coconut.typing.Sequence[T.Mapping[str, int]]'), ("tests", 'T.Mapping[str, Predicate]'), ("tab", 'int'), ("warnings", '_coconut.typing.Sequence[str]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #142 (line in Coconut source)
        __slots__ = ()  #142 (line in Coconut source)
class Lexer(_coconut_data_fields_Lexer[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #142 (line in Coconut source)
    """
    What lexer makes: its actions have the type A, its dfa is the machine that
    it reads with, and its warnings say which of its patterns match nothing.
    """  #153 (line in Coconut source)

    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('rules', 'dfa', 'steps', 'tests', 'tab', 'warnings')  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        rules: T.Any  #142 (line in Coconut source)
        dfa: DFA  #142 (line in Coconut source)
        steps: _coconut.typing.Sequence[T.Mapping[str, int]]  #142 (line in Coconut source)
        tests: T.Mapping[str, Predicate]  #142 (line in Coconut source)
        tab: int  #142 (line in Coconut source)
        warnings: _coconut.typing.Sequence[str]  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rules, dfa, steps, tests, tab, warnings,) = _coconut.data_field_getters(6)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)

    def __repr__(self) -> str:  #155 (line in Coconut source)
        return (f"<Lexer with {len(self.rules)} rules and {len(self.dfa.states)} states>")  #156 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rules', 'dfa', 'steps', 'tests', 'tab', 'warnings'))  #155 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #160 (line in Coconut source)
if TYPE_CHECKING:  #160 (line in Coconut source)
    Rules = _coconut.TypeAliasType("Rules", '_coconut.typing.Sequence[((_coconut.typing.Tuple[str, _coconut.typing.Optional[_coconut_typevar_A_1]]))]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    Rules = _coconut_type_alias('Rules', '_coconut.typing.Sequence[((_coconut.typing.Tuple[str, _coconut.typing.Optional[_coconut_typevar_A_1]]))]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #160 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #163 (line in Coconut source)

def lexer(  #163 (line in Coconut source)
    macros: str,  #164 (line in Coconut source)
    rules: Rules[_coconut_typevar_A_2],  #165 (line in Coconut source)
    tab: int=8,  #166 (line in Coconut source)
    **tests: Predicate  #167 (line in Coconut source)
    ) -> Lexer[_coconut_typevar_A_2]:  #168 (line in Coconut source)
    """
    -- a lexer, from the definitions of macros, and rules, which are patterns
    --  with their actions, or None to go past something. The keyword
    --  arguments are what a pattern / {name} tests: a function of the user's
    --  state (see alexScanUser), the input before what was matched, how long
    --  it is, and the input after it
    """  #175 (line in Coconut source)
    _coconut_where_known_0 = readMacros(macros)  #177 (line in Coconut source)
    _coconut_where_patterns_0 = [readPattern(_coconut_where_known_0, text) for text, _ in rules]  #178 (line in Coconut source)
    _coconut_where_codes_0 = ["0", *sorted({c for p in _coconut_where_patterns_0 for c in p.startCodes} - {"0"})]  #179 (line in Coconut source)
    _coconut_where_dfa_0 = _checked(tests, toDFA(_coconut_where_patterns_0, _coconut_where_codes_0))  #180 (line in Coconut source)
    _coconut_where_steps_0 = [_Steps(_coconut_where_dfa_0, s) for s in _coconut_where_dfa_0.states]  #181 (line in Coconut source)
    _coconut_where_warnings_0 = [  #182 (line in Coconut source)
        f"Regular expression {shown(p.pattern)} matches the empty string."  #183 (line in Coconut source)
        for p in  #184 (line in Coconut source)
        _coconut_where_patterns_0 if not p.startCodes  #185 (line in Coconut source)
        and not (isinstance)(p.pattern, Eps)  #186 (line in Coconut source)
        and nullable(p.pattern)]  #187 (line in Coconut source)


    return Lexer([action for _, action in rules], _coconut_where_dfa_0, _coconut_where_steps_0, tests, tab, _coconut_where_warnings_0)  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexer)  #163 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _checked(tests: T.Mapping[str, T.Any], dfa: DFA) -> DFA:  #191 (line in Coconut source)
    _coconut_where_missing_0 = ", ".join(sorted(  #193 (line in Coconut source)
        {a.test for s in dfa.states for a in s.accepts if a.test is not None}  #194 (line in Coconut source)
        - set(tests)))  #195 (line in Coconut source)


    if _coconut_where_missing_0:  #192 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"lexer: there isn't a function for {_coconut_where_missing_0}")  #192 (line in Coconut source)
    return dfa  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #191 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #199 (line in Coconut source)

def state(codes: str, rules: Rules[_coconut_typevar_A_3]) -> Rules[_coconut_typevar_A_3]:  #199 (line in Coconut source)
    """
    <codes> { rules }
    -- rules that are only used in the states with these names, which have
    --  commas between them: [..., *state("string", [...])]
    """  #204 (line in Coconut source)
    return [(f"<{codes}> {text}", action) for text, action in rules]  #205 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #199 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #211 (line in Coconut source)
class _coconut_union_AlexReturn(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_4]):  #211 (line in Coconut source)
    """
    data AlexReturn a = AlexEOF | AlexError AlexInput | AlexSkip AlexInput Int | AlexToken AlexInput Int a
    -- that there isn't any more, where nothing matches, or the input after
    --  what was matched, and how long that was, with its action
    """  #216 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    if TYPE_CHECKING:  #211 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AlexReturn[_coconut.typing.Any]], ...]]'  #211 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AlexReturn[_coconut.typing.Any]]]'  #211 (line in Coconut source)
    else:  #211 (line in Coconut source)
        _coconut_union_variants = ('AlexEOF', 'AlexError', 'AlexSkip', 'AlexToken')  #211 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AlexReturn = _coconut.class_named(_coconut_py_str('AlexReturn'))(_coconut_union_AlexReturn)  #211 (line in Coconut source)
class AlexEOF(_coconut_union_AlexReturn[_coconut_typevar_A_4], _coconut.collections.namedtuple("AlexEOF", ()), _coconut.union_variant):  #217 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ()  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)

if TYPE_CHECKING:  #218 (line in Coconut source)
    class _coconut_data_fields_AlexError(_coconut.typing.Tuple['AlexInput'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #218 (line in Coconut source)
        __match_args__ = ('input',)  #218 (line in Coconut source)
        def __new__(cls, input: 'AlexInput') -> 'AlexError[_coconut.typing.Any]':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def input(self) -> 'AlexInput':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    class _coconut_data_fields_AlexError(_coconut.NamedTuple("AlexError", [("input", 'AlexInput')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #218 (line in Coconut source)
        __slots__ = ()  #218 (line in Coconut source)
class AlexError(_coconut_union_AlexReturn[_coconut_typevar_A_4], _coconut_data_fields_AlexError[_coconut_typevar_A_4], _coconut.union_variant):  #218 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('input',)  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        input: AlexInput  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (input,) = _coconut.data_field_getters(1)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('input',))  #218 (line in Coconut source)
if TYPE_CHECKING:  #219 (line in Coconut source)
    class _coconut_data_fields_AlexSkip(_coconut.typing.Tuple['AlexInput', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #219 (line in Coconut source)
        __match_args__ = ('input', 'length')  #219 (line in Coconut source)
        def __new__(cls, input: 'AlexInput', length: 'int') -> 'AlexSkip[_coconut.typing.Any]':  #219 (line in Coconut source)
            raise _coconut.NotImplementedError()  #219 (line in Coconut source)
        @_coconut.property  #219 (line in Coconut source)
        def input(self) -> 'AlexInput':  #219 (line in Coconut source)
            raise _coconut.NotImplementedError()  #219 (line in Coconut source)
        @_coconut.property  #219 (line in Coconut source)
        def length(self) -> 'int':  #219 (line in Coconut source)
            raise _coconut.NotImplementedError()  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    class _coconut_data_fields_AlexSkip(_coconut.NamedTuple("AlexSkip", [("input", 'AlexInput'), ("length", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #219 (line in Coconut source)
        __slots__ = ()  #219 (line in Coconut source)
class AlexSkip(_coconut_union_AlexReturn[_coconut_typevar_A_4], _coconut_data_fields_AlexSkip[_coconut_typevar_A_4], _coconut.union_variant):  #219 (line in Coconut source)
    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ('input', 'length')  #219 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        input: AlexInput  #219 (line in Coconut source)
        length: int  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #219 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (input, length,) = _coconut.data_field_getters(2)  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('input', 'length'))  #219 (line in Coconut source)
if TYPE_CHECKING:  #220 (line in Coconut source)
    class _coconut_data_fields_AlexToken(_coconut.typing.Tuple['AlexInput', 'int', '_coconut_typevar_A_4'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #220 (line in Coconut source)
        __match_args__ = ('input', 'length', 'action')  #220 (line in Coconut source)
        def __new__(cls, input: 'AlexInput', length: 'int', action: '_coconut_typevar_A_4'):  #220 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #220 (line in Coconut source)
        @_coconut.property  #220 (line in Coconut source)
        def input(self) -> 'AlexInput':  #220 (line in Coconut source)
            raise _coconut.NotImplementedError()  #220 (line in Coconut source)
        @_coconut.property  #220 (line in Coconut source)
        def length(self) -> 'int':  #220 (line in Coconut source)
            raise _coconut.NotImplementedError()  #220 (line in Coconut source)
        @_coconut.property  #220 (line in Coconut source)
        def action(self) -> '_coconut_typevar_A_4':  #220 (line in Coconut source)
            raise _coconut.NotImplementedError()  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    class _coconut_data_fields_AlexToken(_coconut.NamedTuple("AlexToken", [("input", 'AlexInput'), ("length", 'int'), ("action", '_coconut_typevar_A_4')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #220 (line in Coconut source)
        __slots__ = ()  #220 (line in Coconut source)
class AlexToken(_coconut_union_AlexReturn[_coconut_typevar_A_4], _coconut_data_fields_AlexToken[_coconut_typevar_A_4], _coconut.union_variant):  #220 (line in Coconut source)
    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ('input', 'length', 'action')  #220 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        input: AlexInput  #220 (line in Coconut source)
        length: int  #220 (line in Coconut source)
        action: _coconut_typevar_A_4  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #220 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (input, length, action,) = _coconut.data_field_getters(3)  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('input', 'length', 'action'))  #220 (line in Coconut source)


if TYPE_CHECKING:  #211 (line in Coconut source)
    AlexReturn: _coconut.typing.TypeAlias = _coconut.typing.Union[AlexEOF[_coconut_typevar_A_4], AlexError[_coconut_typevar_A_4], AlexSkip[_coconut_typevar_A_4], AlexToken[_coconut_typevar_A_4]]  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    _coconut_union_AlexReturn.__union_variants__ = (AlexEOF, AlexError, AlexSkip, AlexToken)  #211 (line in Coconut source)
    _coconut_union_AlexReturn.__union__ = _coconut_union_AlexReturn  #211 (line in Coconut source)
    AlexReturn = _coconut_union_AlexReturn  #211 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def alexScan(lex: Lexer[_coconut_typevar_A_5], before: AlexInput, code: str="0") -> AlexReturn[_coconut_typevar_A_5]:  #223 (line in Coconut source)
    """
    alexScan :: AlexInput -> Int -> AlexReturn action
    -- what the start of the input is, in the state with this name
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(alexScanUser)(lex, None, before, code)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexScan)  #223 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def alexScanUser(  #231 (line in Coconut source)
    lex: Lexer[_coconut_typevar_A_6],  #232 (line in Coconut source)
    user: T.Any,  #233 (line in Coconut source)
    before: AlexInput,  #234 (line in Coconut source)
    code: str="0"  #235 (line in Coconut source)
    ) -> AlexReturn[_coconut_typevar_A_6]:  #236 (line in Coconut source)
    """
    alexScanUser :: user -> AlexInput -> Int -> AlexReturn action
    -- user is given to the functions that patterns can test things with
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(_returned)(lex, before, _run(  #241 (line in Coconut source)
        lex, user, before, before.text, before.pos.offset, _start(lex, code), None))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexScanUser)  #231 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _start(lex: Lexer[T.Any], code: str) -> int:  #246 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := lex.dfa.starts.get(code)) is None:  #247 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"there isn't a state called {code}")  #247 (line in Coconut source)
    return __coconut_none_coalesce_0__  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #246 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def _run(  #250 (line in Coconut source)
    lex: Lexer[T.Any],  #251 (line in Coconut source)
    user: T.Any,  #252 (line in Coconut source)
    before: AlexInput,  #253 (line in Coconut source)
    text: str,  #254 (line in Coconut source)
    at: int,  #255 (line in Coconut source)
    current: int,  #256 (line in Coconut source)
    last: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]) -> (  #257 (line in Coconut source)
    _coconut.typing.Tuple[int, _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]]):  #258 (line in Coconut source)
    """Where it has to stop, and the last place where a rule matched, with which one it was."""  #259 (line in Coconut source)
    while True:  #250 (line in Coconut source)
        _coconut_where_accepts_0 = lex.dfa.states[current].accepts  #265 (line in Coconut source)
        _coconut_where_now_0 = last if not _coconut_where_accepts_0 else (last if (__coconut_none_coalesce_1__ := _accepted(lex, user, before, at, _coconut_where_accepts_0)) is None else __coconut_none_coalesce_1__)  #266 (line in Coconut source)
        _coconut_where_following_0 = lex.steps[current][text[at]] if at < len(text) else -1  #267 (line in Coconut source)


        if _coconut_where_following_0 < 0:  #263 (line in Coconut source)
            return (at, _coconut_where_now_0)  #263 (line in Coconut source)
        try:  #263 (line in Coconut source)
            _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #263 (line in Coconut source)
        except _coconut.NameError:  #263 (line in Coconut source)
            _coconut_tre_check_0 = False  #263 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #263 (line in Coconut source)
            (lex, user, before, text, at, current, last,) = (lex, user, before, text, at + 1, _coconut_where_following_0, _coconut_where_now_0,)  #263 (line in Coconut source)
            continue  #263 (line in Coconut source)
        else:  #263 (line in Coconut source)
            return _coconut_tail_call_of(_run)(lex, user, before, text, at + 1, _coconut_where_following_0, _coconut_where_now_0)  #263 (line in Coconut source)
        return None  #250 (line in Coconut source)

_coconut_recursive_func_0 = _run  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #250 (line in Coconut source)


def _accepted(  #270 (line in Coconut source)
    lex: Lexer[T.Any],  #271 (line in Coconut source)
    user: T.Any,  #272 (line in Coconut source)
    before: AlexInput,  #273 (line in Coconut source)
    at: int,  #274 (line in Coconut source)
    accepts: _coconut.typing.Sequence[Accept]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]:  #275 (line in Coconut source)
    return next((  #277 (line in Coconut source)
            (at, a.rule)  #279 (line in Coconut source)
            for a in accepts  #280 (line in Coconut source)
            if not a.conditional() or _holds(lex, user, before, at, a)),  #281 (line in Coconut source)
        None)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accepted)  #270 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _holds(  #287 (line in Coconut source)
    lex: Lexer[T.Any],  #288 (line in Coconut source)
    user: T.Any,  #289 (line in Coconut source)
    before: AlexInput,  #290 (line in Coconut source)
    at: int,  #291 (line in Coconut source)
    a: Accept  #292 (line in Coconut source)
    ) -> bool:  #293 (line in Coconut source)
    if TYPE_CHECKING:  #287 (line in Coconut source)
        return (maybe(True, (_coconut_partial(_coconut_in, before.previous)), a.before)  #294 (line in Coconut source)
            and (a.ahead is None or _run(  #295 (line in Coconut source)
                lex, user, before, before.text, at, a.ahead, None  #296 (line in Coconut source)
            )[1] is not None)  #297 (line in Coconut source)
            and (a.test is None or lex.tests[a.test](  #298 (line in Coconut source)
                user, before, at - before.pos.offset, _after(lex, before, at))))  #299 (line in Coconut source)
    else:  #294 (line in Coconut source)
        _coconut_tail_operand_0 = maybe(True, (_coconut_partial(_coconut_in, before.previous)), a.before)  #294 (line in Coconut source)
        if not _coconut_tail_operand_0:  #295 (line in Coconut source)
            return _coconut_tail_operand_0  #295 (line in Coconut source)
        if not (a.ahead is None):  #295 (line in Coconut source)
            if not (_run(  #295 (line in Coconut source)
                    lex, user, before, before.text, at, a.ahead, None  #296 (line in Coconut source)
                )[1] is not None):  #297 (line in Coconut source)
                return False  #295 (line in Coconut source)
        if a.test is None:  #298 (line in Coconut source)
            return True  #298 (line in Coconut source)
        return _coconut_tail_call_of(lex.tests[a.test])(  #298 (line in Coconut source)
                user, before, at - before.pos.offset, _after(lex, before, at))  #299 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holds)  #287 (line in Coconut source)


def _after(lex: Lexer[T.Any], before: AlexInput, at: int) -> AlexInput:  #304 (line in Coconut source)
    _coconut_where_passed_0 = before.text[before.pos.offset:at]  #307 (line in Coconut source)


    return AlexInput(  #304 (line in Coconut source)
        alexMove(before.pos, _coconut_where_passed_0, lex.tab), _coconut_where_passed_0[-1:] or before.previous, before.text)  #305 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #304 (line in Coconut source)


if TYPE_CHECKING:  #310 (line in Coconut source)
    def _returned(lex: Lexer[T.Any], before: AlexInput, found: (_coconut.typing.Tuple[int, _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]])) -> AlexReturn[T.Any]:  #310 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #310 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.tuple) and _coconut.len(found) == 2:  #310 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = found[1]  #310 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 is None or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #310 (line in Coconut source)
                    pass  #310 (line in Coconut source)
                else:  #310 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #310 (line in Coconut source)
            else:  #310 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(found, found if not _coconut.isinstance(found, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #310 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #316 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #316 (line in Coconut source)
            _coconut_case_item_0 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #316 (line in Coconut source)
            assert _coconut_case_item_0 is None  #316 (line in Coconut source)
            _coconut_case_at_0 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #316 (line in Coconut source)
            return (AlexEOF() if before.pos.offset >= len(before.text)  #317 (line in Coconut source)
                else AlexError(_after(lex, before, _coconut_case_at_0)))  #318 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #320 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #320 (line in Coconut source)
            _coconut_case_item_1 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #320 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #320 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #320 (line in Coconut source)
            _coconut_case_at_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #320 (line in Coconut source)
            rule = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #320 (line in Coconut source)
            _coconut_where_after_0 = _after(lex, before, _coconut_case_at_1)  #323 (line in Coconut source)
            _coconut_where_length_0 = _coconut_case_at_1 - before.pos.offset  #324 (line in Coconut source)
            _coconut_where_action_0 = lex.rules[rule]  #325 (line in Coconut source)


            # Lists of tokens:


            return (AlexSkip(_coconut_where_after_0, _coconut_where_length_0) if _coconut_where_action_0 is None else AlexToken(_coconut_where_after_0, _coconut_where_length_0, _coconut_where_action_0))  #321 (line in Coconut source)

        raise _coconut.NotImplementedError  #310 (line in Coconut source)
else:  #310 (line in Coconut source)
    @_coconut_match_params('3 lex, before, found', {"lex": 'Lexer[T.Any]', "before": 'AlexInput', "found": '(_coconut.typing.Tuple[int, _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]])', "return": 'AlexReturn[T.Any]'})  #310 (line in Coconut source)
    def _returned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #310 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #310 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #310 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #310 (line in Coconut source)
        if not _coconut_match_check_0:  #316 (line in Coconut source)
            if not TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #316 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #317 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("lex" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs):  #316 (line in Coconut source)
                    _coconut_match_set_name_lex = _coconut_match_args[0]  #316 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_args[1]  #316 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2]  #316 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[1] is None):  #316 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_0[0]  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_0 = True  #316 (line in Coconut source)
                if _coconut_match_check_0:  #316 (line in Coconut source)
                    lex = _coconut_match_set_name_lex  #316 (line in Coconut source)
                    before = _coconut_match_set_name_before  #316 (line in Coconut source)
                    at = _coconut_match_set_name_at  #316 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #316 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(lex, before, (at, None))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #316 (line in Coconut source)

                    return (AlexEOF() if before.pos.offset >= len(before.text)  #317 (line in Coconut source)
                        else AlexError(_after(lex, before, at)))  #318 (line in Coconut source)

        if not _coconut_match_check_0:  #320 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #320 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("lex" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                    _coconut_match_set_name_lex = _coconut_match_args[0]  #320 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_args[1]  #320 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2]  #320 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #320 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[1]  #320 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #320 (line in Coconut source)
                            _coconut_match_set_name_at = _coconut_match_temp_2[0]  #320 (line in Coconut source)
                            _coconut_match_set_name_rule = _coconut_match_temp_2[1]  #320 (line in Coconut source)
                            if not _coconut_match_kwargs:  #320 (line in Coconut source)
                                _coconut_match_check_0 = True  #320 (line in Coconut source)
                if _coconut_match_check_0:  #320 (line in Coconut source)
                    lex = _coconut_match_set_name_lex  #320 (line in Coconut source)
                    before = _coconut_match_set_name_before  #320 (line in Coconut source)
                    at = _coconut_match_set_name_at  #320 (line in Coconut source)
                    rule = _coconut_match_set_name_rule  #320 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #320 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(lex, before, (_, (at, rule)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #320 (line in Coconut source)

                    _coconut_where_after_0 = _after(lex, before, at)  #323 (line in Coconut source)
                    _coconut_where_length_0 = at - before.pos.offset  #324 (line in Coconut source)
                    _coconut_where_action_0 = lex.rules[rule]  #325 (line in Coconut source)





                    return (AlexSkip(_coconut_where_after_0, _coconut_where_length_0) if _coconut_where_action_0 is None else AlexToken(_coconut_where_after_0, _coconut_where_length_0, _coconut_where_action_0))  #321 (line in Coconut source)


        if _coconut_match_check_0 is False:  #310 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _returned', _coconut_match_args, _coconut_match_kwargs)  #310 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #331 (line in Coconut source)

def _tokens(  #331 (line in Coconut source)
    lex: Lexer[T.Any],  #332 (line in Coconut source)
    use: _coconut.typing.Callable[[T.Any, AlexPosn, T.Any], _coconut_typevar_A_7],  #333 (line in Coconut source)
    complain: _coconut.typing.Callable[[AlexPosn], str],  #334 (line in Coconut source)
    text: T.AnyStr  #335 (line in Coconut source)
    ) -> T.List[_coconut_typevar_A_7]:  #336 (line in Coconut source)
    _coconut_where_whole_0 = (  #338 (line in Coconut source)
        text.decode("utf-8", "surrogateescape") if (_coconut.isinstance)(text, bytes) else text)  #339 (line in Coconut source)
    _coconut_where_part_0 = (  #341 (line in Coconut source)
        (((lambda _coconut_obj: _coconut_obj.encode("utf-8", "surrogateescape")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8", "surrogateescape"))) if (_coconut.isinstance)(text, bytes) else ident)  #342 (line in Coconut source)


    return [*unfold(_coconut_partial(_next_token, lex, use, complain, _coconut_where_part_0), alexStart(_coconut_where_whole_0)),]  #337 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens)  #331 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _next_token(  #346 (line in Coconut source)
    lex: Lexer[T.Any],  #347 (line in Coconut source)
    use: T.Any,  #348 (line in Coconut source)
    complain: _coconut.typing.Callable[[AlexPosn], str],  #349 (line in Coconut source)
    part: T.Any,  #350 (line in Coconut source)
    before: AlexInput) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, AlexInput])]:  #351 (line in Coconut source)
    while True:  #346 (line in Coconut source)
        _coconut_case_match_to_0 = alexScan(lex, before)  #353 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #354 (line in Coconut source)
        if TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #354 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, AlexEOF):  #354 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is AlexEOF and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, AlexEOF, 'AlexEOF', 0)  #354 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #354 (line in Coconut source)
                _coconut_case_match_check_0 = True  #354 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #354 (line in Coconut source)
            return None  #355 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #356 (line in Coconut source)
            if TYPE_CHECKING:  #356 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #356 (line in Coconut source)
                _coconut_match_set_name_after = _coconut.unmatched  #356 (line in Coconut source)
                after = _coconut.unmatched  #356 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AlexError):  #356 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is AlexError and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, AlexError, 'AlexError', 1)  #356 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #356 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_4[0]  #356 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #356 (line in Coconut source)
            if _coconut_case_match_check_0:  #356 (line in Coconut source)
                after = _coconut_match_set_name_after  #356 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #356 (line in Coconut source)
                return _coconut_tail_call_of(error)(complain(after.pos))  #357 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #358 (line in Coconut source)
            if TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #358 (line in Coconut source)
            _coconut_case_match_check_0 = True  #358 (line in Coconut source)
            if _coconut_case_match_check_0:  #358 (line in Coconut source)
                _coconut_case_match_check_0 = False  #358 (line in Coconut source)
                if not _coconut_case_match_check_0:  #358 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, AlexSkip):  #358 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is AlexSkip and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, AlexSkip, 'AlexSkip', 2)  #358 (line in Coconut source)
                        if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[1] == 0):  #358 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #358 (line in Coconut source)

                if not _coconut_case_match_check_0:  #358 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, AlexToken):  #358 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is AlexToken and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, AlexToken, 'AlexToken', 3)  #358 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[1] == 0):  #358 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #358 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #358 (line in Coconut source)
                return _coconut_tail_call_of(error)(f"a rule matches nothing at all at {_line_of(before.pos)}")  #359 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #360 (line in Coconut source)
                _coconut_match_set_name_after = _coconut.unmatched  #360 (line in Coconut source)
                after = _coconut.unmatched  #360 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AlexSkip):  #360 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is AlexSkip and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, AlexSkip, 'AlexSkip', 2)  #360 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #360 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_7[0]  #360 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #360 (line in Coconut source)
            if _coconut_case_match_check_0:  #360 (line in Coconut source)
                after = _coconut_match_set_name_after  #360 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #360 (line in Coconut source)
                try:  #361 (line in Coconut source)
                    _coconut_tre_check_0 = _next_token is _coconut_recursive_func_1  #361 (line in Coconut source)
                except _coconut.NameError:  #361 (line in Coconut source)
                    _coconut_tre_check_0 = False  #361 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #361 (line in Coconut source)
                    (lex, use, complain, part, before,) = (lex, use, complain, part, after,)  #361 (line in Coconut source)
                    continue  #361 (line in Coconut source)
                else:  #361 (line in Coconut source)
                    return _coconut_tail_call_of(_next_token)(lex, use, complain, part, after)  #361 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #362 (line in Coconut source)
            if TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #362 (line in Coconut source)
                _coconut_match_set_name_after = _coconut.unmatched  #362 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #362 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #362 (line in Coconut source)
                after = _coconut.unmatched  #362 (line in Coconut source)
                n = _coconut.unmatched  #362 (line in Coconut source)
                action = _coconut.unmatched  #362 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AlexToken):  #362 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is AlexToken and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, AlexToken, 'AlexToken', 3)  #362 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #362 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_8[0]  #362 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_8[1]  #362 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_8[2]  #362 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #362 (line in Coconut source)
            if _coconut_case_match_check_0:  #362 (line in Coconut source)
                after = _coconut_match_set_name_after  #362 (line in Coconut source)
                n = _coconut_match_set_name_n  #362 (line in Coconut source)
                action = _coconut_match_set_name_action  #362 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #362 (line in Coconut source)
                return use(action, before.pos, part(before.take(n))), after  #363 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #353 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, AlexEOF) or _coconut.isinstance(_coconut_case_match_to_0, AlexError) or _coconut.isinstance(_coconut_case_match_to_0, AlexSkip) or _coconut.isinstance(_coconut_case_match_to_0, AlexToken):  #353 (line in Coconut source)
                    _coconut.match_already_handled()  #353 (line in Coconut source)
                else:  #353 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #353 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #353 (line in Coconut source)
        return None  #346 (line in Coconut source)
_coconut_recursive_func_1 = _next_token  #346 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_token)  #346 (line in Coconut source)


def _line_of(pos: AlexPosn) -> str:  #366 (line in Coconut source)
    return f"line {pos.line}, column {pos.column}"  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_of)  #366 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def alexScanTokens(lex: Lexer[_coconut.typing.Callable[[T.AnyStr], _coconut_typevar_A_8]], text: T.AnyStr) -> T.List[_coconut_typevar_A_8]:  #369 (line in Coconut source)
    """
    alexScanTokens :: String -> [token]
    -- with %wrapper "basic": what the actions give for the tokens of a text
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(_tokens)(lex, lambda action, _, s: action(s), const("lexical error"), text)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexScanTokens)  #369 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def alexScanPosnTokens(  #377 (line in Coconut source)
    lex: Lexer[_coconut.typing.Callable[[AlexPosn, T.AnyStr], _coconut_typevar_A_9]],  #378 (line in Coconut source)
    text: T.AnyStr  #379 (line in Coconut source)
    ) -> T.List[_coconut_typevar_A_9]:  #380 (line in Coconut source)
    """
    alexScanTokens :: String -> [token]
    -- with %wrapper "posn": the actions are also given where each token is
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(_tokens)(lex, lambda action, pos, s: action(pos, s), _lexical_error, text)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexScanPosnTokens)  #377 (line in Coconut source)


def _lexical_error(pos: AlexPosn) -> str:  #388 (line in Coconut source)
    return f"lexical error at {_line_of(pos)}"  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lexical_error)  #388 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def alexGScan(lex: Lexer[T.Any], stop: T.Any, user: T.Any, text: str) -> T.Any:  #391 (line in Coconut source)
    """
    alexGScan :: StopAction state result -> state -> String -> result
    -- with %wrapper "gscan": each action gets the place, the character
    --  before it, the input from there on, its length, a function for going
    --  on, and the start code and state, which it's to be given again. At the
    --  end, or an error, it's stop(pos, previous, rest, (code, state))
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(_gscan)(lex, stop, alexStart(text), ("0", user))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexGScan)  #391 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def _gscan(lex: Lexer[T.Any], stop: T.Any, before: AlexInput, at: (_coconut.typing.Tuple[str, T.Any])) -> T.Any:  #402 (line in Coconut source)
    while True:  #402 (line in Coconut source)
        rest = before.text[before.pos.offset:]  #403 (line in Coconut source)
        _coconut_case_match_to_1 = alexScan(lex, before, at[0])  #404 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #405 (line in Coconut source)
        if TYPE_CHECKING:  #405 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #405 (line in Coconut source)
        _coconut_case_match_check_1 = True  #405 (line in Coconut source)
        if _coconut_case_match_check_1:  #405 (line in Coconut source)
            _coconut_case_match_check_1 = False  #405 (line in Coconut source)
            if not _coconut_case_match_check_1:  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, AlexEOF):  #405 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AlexEOF and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AlexEOF, 'AlexEOF', 0)  #405 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #405 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #405 (line in Coconut source)

            if not _coconut_case_match_check_1:  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, AlexError):  #405 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AlexError and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, AlexError, 'AlexError', 1)  #405 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #405 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #405 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #405 (line in Coconut source)
            return _coconut_tail_call_of(stop)(before.pos, before.previous, rest, at)  #406 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #407 (line in Coconut source)
            if TYPE_CHECKING:  #407 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #407 (line in Coconut source)
                _coconut_match_set_name_after = _coconut.unmatched  #407 (line in Coconut source)
                after = _coconut.unmatched  #407 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AlexSkip):  #407 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AlexSkip and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, AlexSkip, 'AlexSkip', 2)  #407 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #407 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_11[0]  #407 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #407 (line in Coconut source)
            if _coconut_case_match_check_1:  #407 (line in Coconut source)
                after = _coconut_match_set_name_after  #407 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #407 (line in Coconut source)
                try:  #408 (line in Coconut source)
                    _coconut_tre_check_0 = _gscan is _coconut_recursive_func_2  #408 (line in Coconut source)
                except _coconut.NameError:  #408 (line in Coconut source)
                    _coconut_tre_check_0 = False  #408 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #408 (line in Coconut source)
                    (lex, stop, before, at,) = (lex, stop, after, at,)  #408 (line in Coconut source)
                    continue  #408 (line in Coconut source)
                else:  #408 (line in Coconut source)
                    return _coconut_tail_call_of(_gscan)(lex, stop, after, at)  #408 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #409 (line in Coconut source)
            if TYPE_CHECKING:  #409 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #409 (line in Coconut source)
                _coconut_match_set_name_after = _coconut.unmatched  #409 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #409 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #409 (line in Coconut source)
                after = _coconut.unmatched  #409 (line in Coconut source)
                n = _coconut.unmatched  #409 (line in Coconut source)
                action = _coconut.unmatched  #409 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AlexToken):  #409 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AlexToken and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, AlexToken, 'AlexToken', 3)  #409 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #409 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_12[0]  #409 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_12[1]  #409 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_12[2]  #409 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #409 (line in Coconut source)
            if _coconut_case_match_check_1:  #409 (line in Coconut source)
                after = _coconut_match_set_name_after  #409 (line in Coconut source)
                n = _coconut_match_set_name_n  #409 (line in Coconut source)
                action = _coconut_match_set_name_action  #409 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #409 (line in Coconut source)
                return _coconut_tail_call_of(action)(  #410 (line in Coconut source)
                    before.pos,  #411 (line in Coconut source)
                    before.previous,  #412 (line in Coconut source)
                    rest,  #413 (line in Coconut source)
                    n,  #414 (line in Coconut source)
                    (lambda to: _gscan(lex, stop, after, to)),  #415 (line in Coconut source)
                    at)  #416 (line in Coconut source)


        # The monad:


        if _coconut_case_match_check_1 is False:  #404 (line in Coconut source)
            if TYPE_CHECKING:  #404 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, AlexEOF) or _coconut.isinstance(_coconut_case_match_to_1, AlexError) or _coconut.isinstance(_coconut_case_match_to_1, AlexSkip) or _coconut.isinstance(_coconut_case_match_to_1, AlexToken):  #404 (line in Coconut source)
                    _coconut.match_already_handled()  #404 (line in Coconut source)
                else:  #404 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #404 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #404 (line in Coconut source)
        return None  #402 (line in Coconut source)
_coconut_recursive_func_2 = _gscan  #402 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gscan)  #402 (line in Coconut source)


class AlexState(_coconut.NamedTuple("AlexState", [("lexer", 'Lexer[T.Any]'), ("input", 'AlexInput'), ("code", 'str'), ("user", 'T.Any'), ("eof", 'T.Any')])):  #423 (line in Coconut source)
    """
    data AlexState = AlexState {alex_pos, alex_inp, alex_chr, alex_scd :: Int, alex_ust :: AlexUserState}
    -- what a lexer knows while it's running. eof is the action for the end
    """  #433 (line in Coconut source)


    __slots__ = ()  #423 (line in Coconut source)
    _coconut_is_data = True  #423 (line in Coconut source)
    __match_args__ = ('lexer', 'input', 'code', 'user', 'eof')  #423 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #423 (line in Coconut source)
    def __eq__(self, other):  #423 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #423 (line in Coconut source)
    def __hash__(self):  #423 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #423 (line in Coconut source)
    if not TYPE_CHECKING:  #423 (line in Coconut source)
        lexer: Lexer[T.Any]  #423 (line in Coconut source)
        input: AlexInput  #423 (line in Coconut source)
        code: str  #423 (line in Coconut source)
        user: T.Any  #423 (line in Coconut source)
        eof: T.Any  #423 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #423 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #423 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #423 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #423 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #423 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lexer, input, code, user, eof,) = _coconut.data_field_getters(5)  #423 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #423 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lexer', 'input', 'code', 'user', 'eof'))  #423 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #436 (line in Coconut source)
if TYPE_CHECKING:  #436 (line in Coconut source)
    class _coconut_data_fields_Alex(_coconut.typing.Tuple['StateT[AlexState, Either, _coconut_typevar_A_10]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_10]):  #436 (line in Coconut source)
        __match_args__ = ('unAlex',)  #436 (line in Coconut source)
        def __new__(cls, unAlex: 'StateT[AlexState, Either, _coconut_typevar_A_10]'):  #436 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #436 (line in Coconut source)
        @_coconut.property  #436 (line in Coconut source)
        def unAlex(self) -> 'StateT[AlexState, Either, _coconut_typevar_A_10]':  #436 (line in Coconut source)
            raise _coconut.NotImplementedError()  #436 (line in Coconut source)
else:  #436 (line in Coconut source)
    class _coconut_data_fields_Alex(_coconut.NamedTuple("Alex", [("unAlex", 'StateT[AlexState, Either, _coconut_typevar_A_10]')]), _coconut.typing.Generic[_coconut_typevar_A_10]):  #436 (line in Coconut source)
        __slots__ = ()  #436 (line in Coconut source)
class Alex(_coconut_data_fields_Alex[_coconut_typevar_A_10], MonadNewtype[_coconut_typevar_A_10], _coconut.typing.Generic[_coconut_typevar_A_10]):  #436 (line in Coconut source)
    """
    newtype Alex a = Alex {unAlex :: AlexState -> Either String (AlexState, a)}
    """  #439 (line in Coconut source)


    __slots__ = ()  #436 (line in Coconut source)
    _coconut_is_data = True  #436 (line in Coconut source)
    __match_args__ = ('unAlex',)  #436 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #436 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #436 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #436 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #436 (line in Coconut source)
    def __eq__(self, other):  #436 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #436 (line in Coconut source)
    def __hash__(self):  #436 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #436 (line in Coconut source)
    if not TYPE_CHECKING:  #436 (line in Coconut source)
        unAlex: StateT[AlexState, Either, _coconut_typevar_A_10]  #436 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #436 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #436 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #436 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #436 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #436 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #436 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unAlex,) = _coconut.data_field_getters(1)  #436 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #436 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #436 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #436 (line in Coconut source)
        __iter_getitem__ = None  #436 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unAlex',))  #436 (line in Coconut source)

_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #442 (line in Coconut source)
if TYPE_CHECKING:  #442 (line in Coconut source)
    AlexAction = _coconut.TypeAliasType("AlexAction", '_coconut.typing.Callable[[AlexInput, int], Alex[_coconut_typevar_A_11]]', type_params=(_coconut_typevar_A_11,))  # type: _coconut.typing.TypeAlias  #442 (line in Coconut source)
else:  #442 (line in Coconut source)
    AlexAction = _coconut_type_alias('AlexAction', '_coconut.typing.Callable[[AlexInput, int], Alex[_coconut_typevar_A_11]]', _coconut.globals(), None, None, (_coconut_typevar_A_11,))  #442 (line in Coconut source)



_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #445 (line in Coconut source)

@_coconut_tco  #456 (line in Coconut source)
def runAlex(  #445 (line in Coconut source)
    lex: Lexer[AlexAction[T.Any]],  #446 (line in Coconut source)
    text: str,  #447 (line in Coconut source)
    action: Alex[_coconut_typevar_A_12],  #448 (line in Coconut source)
    eof: T.Any=None,  #449 (line in Coconut source)
    user: T.Any=None  #450 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_12]:  #451 (line in Coconut source)
    """
    runAlex :: String -> Alex a -> Either String a
    -- eof is the token for the end, or an Alex that gives it (alexEOF), and
    --  user the state at the start that's for the actions (alexInitUserState)
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(runStateT(  #457 (line in Coconut source)
        Alex.resolve(action).unAlex,  #458 (line in Coconut source)
        AlexState(lex, alexStart(text), "0", user, eof)  #459 (line in Coconut source)
        ).__fmap__(_coconut.operator.itemgetter((0))), Right(None))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAlex)  #445 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #463 (line in Coconut source)

@_coconut_tco  #463 (line in Coconut source)
def _gets(func: _coconut.typing.Callable[[AlexState], _coconut_typevar_A_13]) -> Alex[_coconut_typevar_A_13]:  #463 (line in Coconut source)
    return _coconut_tail_call_of(Alex.over)(gets(func))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gets)  #463 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def _sets(func: _coconut.typing.Callable[[AlexState], AlexState]) -> Alex[Unit]:  #466 (line in Coconut source)
    return _coconut_tail_call_of(Alex.over)(modify(func))  #466 (line in Coconut source)


#: alexGetInput :: Alex AlexInput
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sets)  #466 (line in Coconut source)


alexGetInput: Alex[AlexInput] = _gets(((lambda _coconut_obj: _coconut_obj.input) if TYPE_CHECKING else _coconut.operator.attrgetter("input")))  #470 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #470 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def alexSetInput(to: AlexInput) -> Alex[Unit]:  #473 (line in Coconut source)
    """
    alexSetInput :: AlexInput -> Alex ()
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(_sets)(_coconut.operator.methodcaller("_replace", input=to))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexSetInput)  #473 (line in Coconut source)


def alexError(message: str) -> Alex[T.Any]:  #480 (line in Coconut source)
    """
    alexError :: String -> Alex a
    """  #483 (line in Coconut source)
    return Alex(StateT(const(Left(message))))  #484 (line in Coconut source)


#: alexGetStartCode :: Alex Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexError)  #480 (line in Coconut source)


alexGetStartCode: Alex[str] = _gets(((lambda _coconut_obj: _coconut_obj.code) if TYPE_CHECKING else _coconut.operator.attrgetter("code")))  #488 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #488 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def alexSetStartCode(code: str) -> Alex[Unit]:  #491 (line in Coconut source)
    """
    alexSetStartCode :: Int -> Alex ()
    """  #494 (line in Coconut source)
    return _coconut_tail_call_of(_sets)(_coconut.operator.methodcaller("_replace", code=code))  #495 (line in Coconut source)


#: alexGetUserState :: Alex AlexUserState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexSetStartCode)  #491 (line in Coconut source)


alexGetUserState: Alex[T.Any] = _gets(((lambda _coconut_obj: _coconut_obj.user) if TYPE_CHECKING else _coconut.operator.attrgetter("user")))  #499 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #499 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def alexSetUserState(user: T.Any) -> Alex[Unit]:  #502 (line in Coconut source)
    """
    alexSetUserState :: AlexUserState -> Alex ()
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(_sets)(_coconut.operator.methodcaller("_replace", user=user))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexSetUserState)  #502 (line in Coconut source)


if TYPE_CHECKING:  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    def _scanned(s: AlexState, found: AlexReturn[T.Any]) -> Alex[T.Any]:  #509 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #509 (line in Coconut source)
            if _coconut.isinstance(found, AlexEOF) or _coconut.isinstance(found, AlexError) or _coconut.isinstance(found, AlexSkip) or _coconut.isinstance(found, AlexToken):  #509 (line in Coconut source)
                pass  #509 (line in Coconut source)
            else:  #509 (line in Coconut source)
                _coconut.match_must_be_total(found)  #509 (line in Coconut source)
        if _coconut.isinstance(found, AlexEOF):  #511 (line in Coconut source)
            return s.eof if (_coconut.isinstance)(s.eof, Alex) else Alex.__pure__(s.eof)  #511 (line in Coconut source)
        if _coconut.isinstance(found, AlexError):  #512 (line in Coconut source)
            _coconut_case_after_0 = found.input  #512 (line in Coconut source)
            return alexError(_lexical_error(_coconut_case_after_0.pos))  #512 (line in Coconut source)
        if _coconut.isinstance(found, AlexSkip):  #513 (line in Coconut source)
            _coconut_case_after_1 = found.input  #513 (line in Coconut source)
            return alexSetInput(_coconut_case_after_1).__bind__(lambda _: alexMonadScan)  #513 (line in Coconut source)
        if _coconut.isinstance(found, AlexToken):  #514 (line in Coconut source)
            _coconut_case_after_2 = found.input  #514 (line in Coconut source)
            n = found.length  #514 (line in Coconut source)
            action = found.action  #514 (line in Coconut source)
            return alexSetInput(_coconut_case_after_2).__bind__(lambda _: action(s.input, n))  #515 (line in Coconut source)


        #: alexMonadScan :: Alex token
        #: -- the next token
        raise _coconut.NotImplementedError  #509 (line in Coconut source)
else:  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    @_coconut_match_params('2 s, found', {"s": 'AlexState', "found": 'AlexReturn[T.Any]', "return": 'Alex[T.Any]'})  #509 (line in Coconut source)
    def _scanned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #509 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #509 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #509 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #509 (line in Coconut source)
        if not _coconut_match_check_1:  #511 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("s" not in _coconut_match_kwargs):  #511 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[0]  #511 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #511 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, AlexEOF):  #511 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is AlexEOF and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, AlexEOF, 'AlexEOF', 0)  #511 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #511 (line in Coconut source)
                        if not _coconut_match_kwargs:  #511 (line in Coconut source)
                            _coconut_match_check_1 = True  #511 (line in Coconut source)
            if _coconut_match_check_1:  #511 (line in Coconut source)
                s = _coconut_match_set_name_s  #511 (line in Coconut source)

                if (_coconut.isinstance)(s.eof, Alex):  #511 (line in Coconut source)
                    return s.eof  #511 (line in Coconut source)
                return _coconut_tail_call_of(Alex.__pure__)(s.eof)  #511 (line in Coconut source)

        if not _coconut_match_check_1:  #512 (line in Coconut source)
            if _coconut_match_args_len == 2:  #512 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #512 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, AlexError):  #512 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is AlexError and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, AlexError, 'AlexError', 1)  #512 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #512 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_16[0]  #512 (line in Coconut source)
                        if not _coconut_match_kwargs:  #512 (line in Coconut source)
                            _coconut_match_check_1 = True  #512 (line in Coconut source)
            if _coconut_match_check_1:  #512 (line in Coconut source)
                after = _coconut_match_set_name_after  #512 (line in Coconut source)

                return _coconut_tail_call_of(alexError)(_lexical_error(after.pos))  #512 (line in Coconut source)

        if not _coconut_match_check_1:  #513 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("s" not in _coconut_match_kwargs):  #513 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[0]  #513 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #513 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, AlexSkip):  #513 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is AlexSkip and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, AlexSkip, 'AlexSkip', 2)  #513 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #513 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_18[0]  #513 (line in Coconut source)
                        if not _coconut_match_kwargs:  #513 (line in Coconut source)
                            _coconut_match_check_1 = True  #513 (line in Coconut source)
            if _coconut_match_check_1:  #513 (line in Coconut source)
                s = _coconut_match_set_name_s  #513 (line in Coconut source)
                after = _coconut_match_set_name_after  #513 (line in Coconut source)

                return _coconut_tail_call_of(alexSetInput(after).__bind__)(lambda _: alexMonadScan)  #513 (line in Coconut source)

        if not _coconut_match_check_1:  #514 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("s" not in _coconut_match_kwargs):  #514 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[0]  #514 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #514 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, AlexToken):  #514 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is AlexToken and _coconut.len(_coconut_match_temp_19) == 3 else _coconut_match_data_fields(_coconut_match_temp_19, AlexToken, 'AlexToken', 3)  #514 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #514 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_20[0]  #514 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_20[1]  #514 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_20[2]  #514 (line in Coconut source)
                        if not _coconut_match_kwargs:  #514 (line in Coconut source)
                            _coconut_match_check_1 = True  #514 (line in Coconut source)
            if _coconut_match_check_1:  #514 (line in Coconut source)
                s = _coconut_match_set_name_s  #514 (line in Coconut source)
                after = _coconut_match_set_name_after  #514 (line in Coconut source)
                n = _coconut_match_set_name_n  #514 (line in Coconut source)
                action = _coconut_match_set_name_action  #514 (line in Coconut source)

                return _coconut_tail_call_of(alexSetInput(after).__bind__)(lambda _: action(s.input, n))  #515 (line in Coconut source)





        if _coconut_match_check_1 is False:  #509 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scanned', _coconut_match_args, _coconut_match_kwargs)  #509 (line in Coconut source)




alexMonadScan: Alex[T.Any] = Alex.over(get).__bind__(  #520 (line in Coconut source)
    lambda s: _scanned(s, alexScanUser(s.lexer, s.user, s.input, s.code)))  #521 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #520 (line in Coconut source)


def skip(_before: AlexInput, _n: int) -> Alex[T.Any]:  #525 (line in Coconut source)
    """
    skip :: AlexAction token
    -- goes past this one
    """  #529 (line in Coconut source)
    return alexMonadScan  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip)  #525 (line in Coconut source)


def begin(code: str) -> AlexAction[T.Any]:  #533 (line in Coconut source)
    """
    begin :: Int -> AlexAction token
    -- goes past this one, and on in another state
    """  #537 (line in Coconut source)
    return lambda _, _n: alexSetStartCode(code).__bind__(lambda _: alexMonadScan)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(begin)  #533 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #541 (line in Coconut source)

def andBegin(action: AlexAction[_coconut_typevar_A_14], code: str) -> AlexAction[_coconut_typevar_A_14]:  #541 (line in Coconut source)
    """
    andBegin :: AlexAction token -> Int -> AlexAction token
    -- and then goes on in another state
    """  #545 (line in Coconut source)
    return lambda before, n: alexSetStartCode(code).__bind__(lambda _: action(before, n))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(andBegin)  #541 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #549 (line in Coconut source)

def token(func: _coconut.typing.Callable[[AlexInput, int], _coconut_typevar_A_15]) -> AlexAction[_coconut_typevar_A_15]:  #549 (line in Coconut source)
    """
    token :: (AlexInput -> Int -> token) -> AlexAction token
    """  #552 (line in Coconut source)
    return lambda before, n: Alex.__pure__(func(before, n))  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(token)  #549 (line in Coconut source)


__all__ = [  #556 (line in Coconut source)
    "Alex",  #557 (line in Coconut source)
    "AlexAction",  #558 (line in Coconut source)
    "alexError",  #559 (line in Coconut source)
    "AlexError",  #560 (line in Coconut source)
    "alexGetInput",  #561 (line in Coconut source)
    "alexGetStartCode",  #562 (line in Coconut source)
    "alexGetUserState",  #563 (line in Coconut source)
    "alexGScan",  #564 (line in Coconut source)
    "AlexInput",  #565 (line in Coconut source)
    "alexInputPrevChar",  #566 (line in Coconut source)
    "alexMonadScan",  #567 (line in Coconut source)
    "alexMove",  #568 (line in Coconut source)
    "AlexPosn",  #569 (line in Coconut source)
    "AlexReturn",  #570 (line in Coconut source)
    "alexScan",  #571 (line in Coconut source)
    "alexScanPosnTokens",  #572 (line in Coconut source)
    "alexScanTokens",  #573 (line in Coconut source)
    "alexScanUser",  #574 (line in Coconut source)
    "alexSetInput",  #575 (line in Coconut source)
    "alexSetStartCode",  #576 (line in Coconut source)
    "alexSetUserState",  #577 (line in Coconut source)
    "AlexSkip",  #578 (line in Coconut source)
    "alexStart",  #579 (line in Coconut source)
    "alexStartPos",  #580 (line in Coconut source)
    "AlexState",  #581 (line in Coconut source)
    "AlexToken",  #582 (line in Coconut source)
    "andBegin",  #583 (line in Coconut source)
    "begin",  #584 (line in Coconut source)
    "lexer",  #585 (line in Coconut source)
    "Lexer",  #586 (line in Coconut source)
    "Predicate",  #587 (line in Coconut source)
    "Rules",  #588 (line in Coconut source)
    "runAlex",  #589 (line in Coconut source)
    "skip",  #590 (line in Coconut source)
    "state",  #591 (line in Coconut source)
    "token"]  #592 (line in Coconut source)
