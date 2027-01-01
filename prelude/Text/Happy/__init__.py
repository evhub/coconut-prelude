#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52f799e9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Happy/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Happy: makes parsers from grammars, as Haskell's Happy does. They read
each token once, and never go back (LALR(1)), and a grammar that doesn't say
which of two things something is gets found out when the parser is made:

    calc = happy({
        "int": TokenInt,
        "var": TokenVar,
        **{c: Sym(c) for c in "+-*/()="},
    }, {
        "Exp": [
            ("'let' var '=' Exp 'in' Exp", Let),
            ("Exp '+' Exp", Plus),
            ("Exp '-' Exp", Minus),
            ("Exp '*' Exp", Times),
            ("'-' Exp %prec NEG", Negate),
            ("'(' Exp ')'", ident),
            ("int", Int),
            ("var", Var),
        ],
    }, precedence=[nonassoc("in"), left("+", "-"), left("*"), left("NEG")])

    calc(tokens)

The first argument says what the tokens are. Each name has either a type,
whose instances are that token, a value that the token is equal to, or a
function that gives something for a token, or None if it isn't one of these.
A token that isn't there is equal to its name, as 'let' is here.

The second has the rules, with what each can be, and a function of its parts.
What's in quotes isn't given to the function, and other tokens are what's in
their field, if their type has just one, or else themselves. ("" is nothing at
all.) The first rule is what's parsed, or else start says which.

A rule can have parameters, that can be anything that a rule can be made of:

    "sepBy(p, sep)": [("p", x => [x]), ("sepBy(p, sep) sep p", (xs, _, x) => [*xs, x])],
    "Args": [("'(' sepBy(Exp, ',') ')'", ident)],

precedence has operators, those that bind the least first, and says what's
between two of them belongs to. %prec gives a rule the precedence of something
else, and %shift one that's lower than any, so that it goes on as long as it
can. If it still isn't clear what some tokens are, it's an error, unless
expect is how many times that is, and then a parser goes on instead of ending
a rule. calc.info() is a description of everything that the parser does.

Errors are given to a function, whose result is that of the whole parser:

    happy(..., onError=(rest, expected) => Left(...))

with the tokens from the wrong one on, and the names of those that could have
been there. The word error in a rule is for what's missing before some token
that can't come yet. The word catch is for a part that's wrong, after which
the parser goes on: then report=(rest, expected, go_on) => ... is called for
each error, and go_on() is the result of the rest.

An action can be one of a monad's, as monadic(func), and the parser then is
one too. With lexer=(action, eof), such as (alexMonadScan, EOF()), the tokens
come from that action, until the one that's eof, and calc.action() runs it.

Text.Happy.GLR makes parsers of grammars with more than one answer.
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



if TYPE_CHECKING:  #64 (line in Coconut source)
    import typing as T  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    try:  #64 (line in Coconut source)
        T = _coconut.typing  #64 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #64 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #64 (line in Coconut source)

from prelude.base.classes import bind  #66 (line in Coconut source)
from prelude.base.classes import pure  #66 (line in Coconut source)
from prelude.base.types import error  #67 (line in Coconut source)
from prelude.Text.Happy.Grammar import CATCH  #68 (line in Coconut source)
from prelude.Text.Happy.Grammar import EOF  #68 (line in Coconut source)
from prelude.Text.Happy.Grammar import ERROR  #68 (line in Coconut source)
from prelude.Text.Happy.Grammar import Precedence  #68 (line in Coconut source)
from prelude.Text.Happy.Grammar import left  #68 (line in Coconut source)
from prelude.Text.Happy.Grammar import nonassoc  #68 (line in Coconut source)
from prelude.Text.Happy.Grammar import right  #68 (line in Coconut source)
from prelude.Text.Happy.Grammar import toGrammar  #68 (line in Coconut source)
from prelude.Text.Happy.Tables import Accept  #71 (line in Coconut source)
from prelude.Text.Happy.Tables import Cell  #71 (line in Coconut source)
from prelude.Text.Happy.Tables import MustFail  #71 (line in Coconut source)
from prelude.Text.Happy.Tables import Reduce  #71 (line in Coconut source)
from prelude.Text.Happy.Tables import Shift  #71 (line in Coconut source)
from prelude.Text.Happy.Tables import Tables  #71 (line in Coconut source)
from prelude.Text.Happy.Tables import checked  #71 (line in Coconut source)
from prelude.Text.Happy.Tables import genTables  #71 (line in Coconut source)
from prelude.Text.Happy.Tables import info  #71 (line in Coconut source)
from prelude.util import field_names  #74 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    Rules = _coconut.TypeAliasType("Rules", 'T.Mapping[str, _coconut.typing.Sequence[((_coconut.typing.Tuple[str, _coconut.typing.Callable[..., T.Any]]))]]')  # type: _coconut.typing.TypeAlias  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    Rules = _coconut_type_alias('Rules', 'T.Mapping[str, _coconut.typing.Sequence[((_coconut.typing.Tuple[str, _coconut.typing.Callable[..., T.Any]]))]]', _coconut.globals())  #77 (line in Coconut source)



# Actions in monads:


class _Monadic(_coconut.NamedTuple("_Monadic", [("func", '_coconut.typing.Callable[..., T.Any]'), ("looks", 'bool'), ("again", 'bool')])):  #83 (line in Coconut source)
    """An action whose result is an action of a monad."""  #84 (line in Coconut source)


    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('func', 'looks', 'again')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        func: _coconut.typing.Callable[..., T.Any]  #83 (line in Coconut source)
        looks: bool  #83 (line in Coconut source)
        again: bool  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, looks, again,) = _coconut.data_field_getters(3)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'looks', 'again'))  #83 (line in Coconut source)

def monadic(func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #87 (line in Coconut source)
    """
    {% func }
    -- for a rule whose value is the result of an action
    """  #91 (line in Coconut source)
    return _Monadic(func, False, False)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadic)  #87 (line in Coconut source)


def monadicToken(func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #95 (line in Coconut source)
    """
    {%^ func }
    -- the same, but it's also given the next token, before the other parts
    """  #99 (line in Coconut source)
    return _Monadic(func, True, False)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadicToken)  #95 (line in Coconut source)


def monadicAgain(func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #103 (line in Coconut source)
    """
    {%% func }
    -- the same, and then the next token is read again, which the action
    --  has to have put back into the lexer
    """  #108 (line in Coconut source)
    return _Monadic(func, True, True)  #109 (line in Coconut source)


# Tokens:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadicAgain)  #103 (line in Coconut source)


class _Spec(_coconut.NamedTuple("_Spec", [("kind", 'str'), ("test", 'T.Any')])):  #115 (line in Coconut source)
    """How a token is told from others: a function to its value, or None."""  #116 (line in Coconut source)


    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('kind', 'test')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        kind: str  #115 (line in Coconut source)
        test: T.Any  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, test,) = _coconut.data_field_getters(2)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'test'))  #115 (line in Coconut source)

if TYPE_CHECKING:  #119 (line in Coconut source)
    def _test(spec: T.Any) -> (_coconut.typing.Callable[[T.Any], _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any,])]]):  #119 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if _coconut.is_instance(spec, _coconut_case_instance_0):  #122 (line in Coconut source)
            _coconut_case_spec_0 = spec  #122 (line in Coconut source)
            return ((lambda t: (t[0],) if (isinstance)(t, _coconut_case_spec_0) else None) if _has_one_field(_coconut_case_spec_0) else  #122 (line in Coconut source)
                (lambda t: (t,) if (isinstance)(t, _coconut_case_spec_0) else None))  #123 (line in Coconut source)
        _coconut_case_spec_1 = spec  #125 (line in Coconut source)
        if callable(_coconut_case_spec_1):  #125 (line in Coconut source)
            return (lambda t: (found,) if (found := _coconut_case_spec_1(t)) is not None else None)  #126 (line in Coconut source)
        return lambda t: (t,) if t == spec else None  #128 (line in Coconut source)


else:  #119 (line in Coconut source)
    @_coconut_match_params('0 spec', {"spec": 'T.Any', "return": '(_coconut.typing.Callable[[T.Any], _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any,])]])'})  #119 (line in Coconut source)
    def _test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #119 (line in Coconut source)
        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #121 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, type):  #121 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_0  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #121 (line in Coconut source)

                return ((lambda t: (t[0],) if (isinstance)(t, spec) else None) if _has_one_field(spec)  #122 (line in Coconut source)
                    else (lambda t: (t,) if (isinstance)(t, spec) else None))  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #125 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_1  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #125 (line in Coconut source)
                if callable(spec):  #125 (line in Coconut source)

                    return (lambda t: (found,) if (found := spec(t)) is not None else None)  #126 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #128 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_2  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #128 (line in Coconut source)

                return lambda t: (t,) if t == spec else None  #128 (line in Coconut source)



        if _coconut_match_check_0 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




def _has_one_field(tp: type) -> bool:  #131 (line in Coconut source)
    return (_coconut.issubclass(tp, tuple) and len(field_names(tp)) == 1)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_one_field)  #131 (line in Coconut source)


def _specs(kinds: _coconut.typing.Sequence[str], tokens: T.Mapping[str, T.Any]) -> T.List[_Spec]:  #136 (line in Coconut source)
    _coconut_where_named_0 = {  #138 (line in Coconut source)
        name if name[0] == "'" and len(name) > 2 else f"'{name}'": t  #139 (line in Coconut source)
        for name, t in tokens.items()}  #140 (line in Coconut source)


    # Parsers:


    return [_Spec(kind, _test(_coconut_where_named_0.get(kind, kind[1:-1]))) for kind in kinds]  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_specs)  #136 (line in Coconut source)


class _Rule(_coconut.NamedTuple("_Rule", [("name", 'str'), ("size", 'int'), ("given", '_coconut.typing.Sequence[int]'), ("action", 'T.Any')])):  #147 (line in Coconut source)
    """What to do when all of a rule has been read."""  #148 (line in Coconut source)


    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('name', 'size', 'given', 'action')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        name: str  #147 (line in Coconut source)
        size: int  #147 (line in Coconut source)
        given: _coconut.typing.Sequence[int]  #147 (line in Coconut source)
        action: T.Any  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, size, given, action,) = _coconut.data_field_getters(4)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'size', 'given', 'action'))  #147 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #151 (line in Coconut source)
if TYPE_CHECKING:  #151 (line in Coconut source)
    class _coconut_data_fields_Parser(_coconut.typing.Tuple['Tables', '_coconut.typing.Sequence[T.Mapping[str, _coconut.typing.Optional[int]]]', '_coconut.typing.Sequence[T.Mapping[str, int]]', '_coconut.typing.Sequence[(_coconut.typing.Optional[int])]', '_coconut.typing.Sequence[_Rule]', '_coconut.typing.Sequence[_Spec]', 'int', 'T.Any', 'T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #151 (line in Coconut source)
        __match_args__ = ('tables', 'rows', 'gotos', 'defaults', 'rules', 'specs', 'start', 'onError', 'report', 'lexer')  #151 (line in Coconut source)
        def __new__(cls,  #151 (line in Coconut source)
            tables: 'Tables',  #152 (line in Coconut source)
            rows: '_coconut.typing.Sequence[T.Mapping[str, _coconut.typing.Optional[int]]]',  #153 (line in Coconut source)
            gotos: '_coconut.typing.Sequence[T.Mapping[str, int]]',  #154 (line in Coconut source)
            defaults: '_coconut.typing.Sequence[(_coconut.typing.Optional[int])]',  #155 (line in Coconut source)
            rules: '_coconut.typing.Sequence[_Rule]',  #156 (line in Coconut source)
            specs: '_coconut.typing.Sequence[_Spec]',  #157 (line in Coconut source)
            start: 'int',  #158 (line in Coconut source)
            onError: 'T.Any',  #159 (line in Coconut source)
            report: 'T.Any',  #160 (line in Coconut source)
            lexer: 'T.Any') -> 'Parser[_coconut.typing.Any]':  #161 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def tables(self) -> 'Tables':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def rows(self) -> '_coconut.typing.Sequence[T.Mapping[str, _coconut.typing.Optional[int]]]':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def gotos(self) -> '_coconut.typing.Sequence[T.Mapping[str, int]]':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def defaults(self) -> '_coconut.typing.Sequence[(_coconut.typing.Optional[int])]':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def rules(self) -> '_coconut.typing.Sequence[_Rule]':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def specs(self) -> '_coconut.typing.Sequence[_Spec]':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def start(self) -> 'int':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def onError(self) -> 'T.Any':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def report(self) -> 'T.Any':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def lexer(self) -> 'T.Any':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    class _coconut_data_fields_Parser(_coconut.NamedTuple("Parser", [("tables", 'Tables'), ("rows", '_coconut.typing.Sequence[T.Mapping[str, _coconut.typing.Optional[int]]]'), ("gotos", '_coconut.typing.Sequence[T.Mapping[str, int]]'), ("defaults", '_coconut.typing.Sequence[(_coconut.typing.Optional[int])]'), ("rules", '_coconut.typing.Sequence[_Rule]'), ("specs", '_coconut.typing.Sequence[_Spec]'), ("start", 'int'), ("onError", 'T.Any'), ("report", 'T.Any'), ("lexer", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #151 (line in Coconut source)
        __slots__ = ()  #151 (line in Coconut source)
class Parser(_coconut_data_fields_Parser[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #151 (line in Coconut source)
    """
    A parser of lists of tokens, for calling: its rows say what each state
    does for a token, as the number of the next state, or -1 - rule.
    """  #166 (line in Coconut source)

    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('tables', 'rows', 'gotos', 'defaults', 'rules', 'specs', 'start', 'onError', 'report', 'lexer')  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        tables: Tables  #151 (line in Coconut source)
        rows: _coconut.typing.Sequence[T.Mapping[str, _coconut.typing.Optional[int]]]  #151 (line in Coconut source)
        gotos: _coconut.typing.Sequence[T.Mapping[str, int]]  #151 (line in Coconut source)
        defaults: _coconut.typing.Sequence[(_coconut.typing.Optional[int])]  #151 (line in Coconut source)
        rules: _coconut.typing.Sequence[_Rule]  #151 (line in Coconut source)
        specs: _coconut.typing.Sequence[_Spec]  #151 (line in Coconut source)
        start: int  #151 (line in Coconut source)
        onError: T.Any  #151 (line in Coconut source)
        report: T.Any  #151 (line in Coconut source)
        lexer: T.Any  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tables, rows, gotos, defaults, rules, specs, start, onError, report, lexer,) = _coconut.data_field_getters(10)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)

    @_coconut_tco  #168 (line in Coconut source)
    def __call__(self, tokens: _coconut.typing.Iterable[T.Any]) -> _coconut_typevar_A_0:  #168 (line in Coconut source)
        """
        calc :: [Token] -> A
        """  #171 (line in Coconut source)
        return _coconut_tail_call_of(_finished)(  #172 (line in Coconut source)
            self,  #173 (line in Coconut source)
            _begun(self, tokens if (_coconut.isinstance)(tokens, (list, tuple)) else [*tokens,]))  #174 (line in Coconut source)


    @_coconut_tco  #177 (line in Coconut source)
    def action(self) -> T.Any:  #177 (line in Coconut source)
        """
        %lexer
        -- the action that parses what its lexer gives
        """  #181 (line in Coconut source)
        return _coconut_tail_call_of(_finished)(self, _begun(self, None))  #182 (line in Coconut source)


    @_coconut_tco  #184 (line in Coconut source)
    def starting(self, name: str) -> Parser[T.Any]:  #184 (line in Coconut source)
        """
        %name calc name
        -- the parser for another of its starts
        """  #188 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(start=self.tables.starting(name))  #189 (line in Coconut source)


    @_coconut_tco  #191 (line in Coconut source)
    def info(self) -> str:  #191 (line in Coconut source)
        """
        happy --info
        -- the grammar, its conflicts, and what each state does
        """  #195 (line in Coconut source)
        return _coconut_tail_call_of(info)(self.tables)  #196 (line in Coconut source)


    def __repr__(self) -> str:  #198 (line in Coconut source)
        return (f"<Parser with {len(self.rules)} rules and {len(self.rows)} states>")  #199 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tables', 'rows', 'gotos', 'defaults', 'rules', 'specs', 'start', 'onError', 'report', 'lexer'))  #198 (line in Coconut source)

def happy(  #203 (line in Coconut source)
    tokens: T.Mapping[str, T.Any],  #204 (line in Coconut source)
    rules: Rules,  #205 (line in Coconut source)
    start: _coconut.typing.Union[str, _coconut.typing.Sequence[str]]=(),  #206 (line in Coconut source)
    precedence: _coconut.typing.Sequence[Precedence]=(),  #207 (line in Coconut source)
    expect: int=0,  #208 (line in Coconut source)
    partial: bool=False,  #209 (line in Coconut source)
    onError: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any], _coconut.typing.Sequence[str]], T.Any])]=None,  #210 (line in Coconut source)
    report: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any], _coconut.typing.Sequence[str], _coconut.typing.Callable[[], T.Any]], T.Any])]=None,  #211 (line in Coconut source)
    lexer: _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]=None  #212 (line in Coconut source)
    ) -> Parser[T.Any]:  #213 (line in Coconut source)
    """
    -- a parser. start can be the names of a few rules, for starting to choose
    --  from, and a partial one ends where there isn't any more that fits,
    --  rather than at the end
    """  #218 (line in Coconut source)
    _coconut_where_grammar_0 = toGrammar(  #231 (line in Coconut source)
        tokens,  #232 (line in Coconut source)
        rules,  #233 (line in Coconut source)
        [start,] if (_coconut.isinstance)(start, str) else start,  #234 (line in Coconut source)
        precedence,  #235 (line in Coconut source)
        partial)  #236 (line in Coconut source)
    _coconut_where_tables_0 = checked(genTables(_coconut_where_grammar_0), expect)  #238 (line in Coconut source)


    return Parser(  #219 (line in Coconut source)
        _coconut_where_tables_0,  #220 (line in Coconut source)
        [{t: _encoded(c) for t, c in row.items()} for row in _coconut_where_tables_0.actions],  #221 (line in Coconut source)
        [state.gotos for state in _coconut_where_tables_0.states],  #222 (line in Coconut source)
        [None if r is None else -1 - r for r in _coconut_where_tables_0.defaults],  #223 (line in Coconut source)
        [_Rule(p.name, len(p.symbols), p.given, p.action) for p in _coconut_where_grammar_0.productions],  #224 (line in Coconut source)
        _specs(_coconut_where_grammar_0.tokens, tokens),  #225 (line in Coconut source)
        0,  #226 (line in Coconut source)
        (happyError if onError is None else onError),  #227 (line in Coconut source)
        report,  #228 (line in Coconut source)
        lexer)  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(happy)  #203 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    def _encoded(c: Cell) -> _coconut.typing.Optional[int]:  #241 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #241 (line in Coconut source)
            if _coconut.isinstance(c, _coconut.unhandled_data_type(Cell, 3)[0] or Cell):  #241 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Cell)(c))[0]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Shift, 1)[0] or Shift) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Reduce, 1)[0] or Reduce) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Accept, 0)[0] or Accept) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(MustFail, 0)[0] or MustFail):  #241 (line in Coconut source)
                    pass  #241 (line in Coconut source)
                else:  #241 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #241 (line in Coconut source)
            else:  #241 (line in Coconut source)
                _coconut.match_must_be_total(c)  #241 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Cell, 'Cell', 3)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Shift, 'Shift', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Cell, 'Cell', 3)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Reduce, 'Reduce', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Cell, 'Cell', 3)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Accept, 'Accept', 0)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Cell, 'Cell', 3)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, MustFail, 'MustFail', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        if _coconut.isinstance(c, Cell) and _coconut.bool():  #243 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Cell)(c))[0]  #243 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Shift)  #243 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Shift)(_coconut_case_item_0))[0]  #243 (line in Coconut source)
            return n  #243 (line in Coconut source)
        if _coconut.isinstance(c, Cell) and _coconut.bool():  #244 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Cell)(c))[0]  #244 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Reduce)  #244 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Reduce)(_coconut_case_item_1))[0]  #244 (line in Coconut source)
            return -1 - r  #244 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Accept, _coconut.typing.cast(Accept, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #245 (line in Coconut source)
        if _coconut.isinstance(c, Cell) and _coconut.bool():  #245 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Cell)(c))[0]  #245 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #245 (line in Coconut source)
            return -1  #245 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(MustFail, _coconut.typing.cast(MustFail, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #246 (line in Coconut source)
        if _coconut.isinstance(c, Cell) and _coconut.bool():  #246 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Cell)(c))[0]  #246 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_2)  #246 (line in Coconut source)
            return None  #246 (line in Coconut source)


        raise _coconut.NotImplementedError  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    @_coconut_match_params('1 c', {"c": 'Cell', "return": '_coconut.typing.Optional[int]'})  #241 (line in Coconut source)
    def _encoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        if not TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_sentinel  #241 (line in Coconut source)
        if not _coconut_match_check_1:  #243 (line in Coconut source)
            if not TYPE_CHECKING:  #243 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Cell if TYPE_CHECKING or _coconut_type(Cell) is _coconut_type else _coconut_checkable(Cell))) if _coconut_match_args_len == 1 else False  #243 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #243 (line in Coconut source)
                if _coconut_match_args_len == 1:  #243 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #243 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Cell if TYPE_CHECKING or _coconut_type(Cell) is _coconut_type else _coconut_checkable(Cell))):  #243 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_4, Cell, 'Cell', 3)  # type: _coconut_matched_fields  #243 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #243 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_3[0]  #243 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_5, Shift if TYPE_CHECKING or _coconut_type(Shift) is _coconut_type else _coconut_checkable(Shift)):  #243 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Shift, 'Shift', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
                                if _coconut_match_temp_6 is not None:  #243 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_6[0]  #243 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #243 (line in Coconut source)
                                        _coconut_match_check_1 = True  #243 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #243 (line in Coconut source)
                                    _coconut_match_check_1 = None  #243 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_5, Shift, 'Shift', 1, ())  #243 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #243 (line in Coconut source)
                            _coconut_match_check_1 = None  #243 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Cell, 'Cell', 3, ())  #243 (line in Coconut source)
                if _coconut_match_check_1:  #243 (line in Coconut source)
                    n = _coconut_match_set_name_n  #243 (line in Coconut source)

                    return n  #243 (line in Coconut source)

        if not _coconut_match_check_1:  #244 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #244 (line in Coconut source)
                if _coconut_match_args_len == 1:  #244 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #244 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, Cell if TYPE_CHECKING or _coconut_type(Cell) is _coconut_type else _coconut_checkable(Cell))):  #244 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Cell, 'Cell', 3) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_7 else _coconut_match_temp_7  # type: _coconut_matched_fields  #244 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #244 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_8[0]  #244 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_9, Reduce if TYPE_CHECKING or _coconut_type(Reduce) is _coconut_type else _coconut_checkable(Reduce)):  #244 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Reduce, 'Reduce', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                                if _coconut_match_temp_10 is not None:  #244 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_10[0]  #244 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #244 (line in Coconut source)
                                        _coconut_match_check_1 = True  #244 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #244 (line in Coconut source)
                                    _coconut_match_check_1 = None  #244 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_9, Reduce, 'Reduce', 1, ())  #244 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #244 (line in Coconut source)
                            _coconut_match_check_1 = None  #244 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, Cell, 'Cell', 3, ())  #244 (line in Coconut source)
                if _coconut_match_check_1:  #244 (line in Coconut source)
                    r = _coconut_match_set_name_r  #244 (line in Coconut source)

                    return -1 - r  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #245 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #245 (line in Coconut source)
                if _coconut_match_args_len == 1:  #245 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #245 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, Cell if TYPE_CHECKING or _coconut_type(Cell) is _coconut_type else _coconut_checkable(Cell))):  #245 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Cell, 'Cell', 3) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_11 else _coconut_match_temp_11  # type: _coconut_matched_fields  #245 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #245 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12[0]  #245 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_13, Accept if TYPE_CHECKING or _coconut_type(Accept) is _coconut_type else _coconut_checkable(Accept)):  #245 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Accept, 'Accept', 0)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                if _coconut_match_temp_14 is not None:  #245 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #245 (line in Coconut source)
                                        _coconut_match_check_1 = True  #245 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #245 (line in Coconut source)
                                    _coconut_match_check_1 = None  #245 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_13, Accept, 'Accept', 0, ())  #245 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #245 (line in Coconut source)
                            _coconut_match_check_1 = None  #245 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_11, Cell, 'Cell', 3, ())  #245 (line in Coconut source)
                if _coconut_match_check_1:  #245 (line in Coconut source)

                    return -1  #245 (line in Coconut source)

        if not _coconut_match_check_1:  #246 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #246 (line in Coconut source)
                if _coconut_match_args_len == 1:  #246 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #246 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, Cell if TYPE_CHECKING or _coconut_type(Cell) is _coconut_type else _coconut_checkable(Cell))):  #246 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Cell, 'Cell', 3) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_15 else _coconut_match_temp_15  # type: _coconut_matched_fields  #246 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #246 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #246 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_17, MustFail if TYPE_CHECKING or _coconut_type(MustFail) is _coconut_type else _coconut_checkable(MustFail)):  #246 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, MustFail, 'MustFail', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                                if _coconut_match_temp_18 is not None:  #246 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #246 (line in Coconut source)
                                        _coconut_match_check_1 = True  #246 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #246 (line in Coconut source)
                                    _coconut_match_check_1 = None  #246 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_17, MustFail, 'MustFail', 0, ())  #246 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #246 (line in Coconut source)
                            _coconut_match_check_1 = None  #246 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, Cell, 'Cell', 3, ())  #246 (line in Coconut source)
                if _coconut_match_check_1:  #246 (line in Coconut source)

                    return None  #246 (line in Coconut source)



        if not _coconut_match_check_1:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _encoded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #241 (line in Coconut source)




@_coconut_tco  #249 (line in Coconut source)
def happyError(rest: _coconut.typing.Sequence[T.Any], expected: _coconut.typing.Sequence[str]) -> T.Any:  #249 (line in Coconut source)
    """
    happyError :: [Token] -> a
    -- what onError is, unless it's given
    """  #253 (line in Coconut source)
    _coconut_where_wanted_0 = f", instead of {' or '.join(expected)}" if expected else ""  #259 (line in Coconut source)


    # Running:


    #: A state, the value that it was reached with, and what's below.
    return _coconut_tail_call_of(error)(  #254 (line in Coconut source)
        f"parse error at {rest[0]!r}" +  #255 (line in Coconut source)
        _coconut_where_wanted_0 if rest  #256 (line in Coconut source)
        else "parse error at the end" + _coconut_where_wanted_0)  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(happyError)  #249 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Any')  # type: _coconut.typing.TypeAlias  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Any', _coconut.globals())  #266 (line in Coconut source)



class _coconut_union__Result(_coconut.union_base):  #269 (line in Coconut source)
    """What running comes to: a value, or an action, and what comes after it."""  #270 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    if TYPE_CHECKING:  #269 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Done], _coconut.typing.Type[_Wait]], ...]]'  #269 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Result]]'  #269 (line in Coconut source)
    else:  #269 (line in Coconut source)
        _coconut_union_variants = ('_Done', '_Wait')  #269 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Result = _coconut.class_named(_coconut_py_str('_Result'))(_coconut_union__Result)  #269 (line in Coconut source)
class _Done(_coconut_union__Result, _coconut.NamedTuple("_Done", [("value", 'T.Any')]), _coconut.union_variant):  #271 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('value',)  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        value: T.Any  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #271 (line in Coconut source)
class _Wait(_coconut_union__Result, _coconut.NamedTuple("_Wait", [("action", 'T.Any'), ("next", 'T.Any')]), _coconut.union_variant):  #272 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ('action', 'next')  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        action: T.Any  #272 (line in Coconut source)
        next: T.Any  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #272 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action, next,) = _coconut.data_field_getters(2)  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action', 'next'))  #272 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    _Result: _coconut.typing.TypeAlias = _Done | _Wait  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    _coconut_union__Result.__union_variants__ = (_Done, _Wait)  #269 (line in Coconut source)
    _coconut_union__Result.__union__ = _coconut_union__Result  #269 (line in Coconut source)
    _Result = _coconut_union__Result  #269 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def _begun(p: Parser[T.Any], tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]) -> _Result:  #275 (line in Coconut source)
    return _coconut_tail_call_of(_next)(p, (p.start, None, None), tokens, 0)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begun)  #275 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def _finished(p: Parser[T.Any], r: _Result) -> T.Any:  #279 (line in Coconut source)
    _coconut_case_match_to_0 = r  #280 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #281 (line in Coconut source)
    if TYPE_CHECKING:  #281 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #281 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #281 (line in Coconut source)
        x = _coconut.unmatched  #281 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, _Done):  #281 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Done and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Done, '_Done', 1)  #281 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #281 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_19[0]  #281 (line in Coconut source)
            _coconut_case_match_check_0 = True  #281 (line in Coconut source)
    if _coconut_case_match_check_0:  #281 (line in Coconut source)
        x = _coconut_match_set_name_x  #281 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #281 (line in Coconut source)
        if p.lexer is not None:  #281 (line in Coconut source)
            return _coconut_tail_call_of(pure)(x)  #281 (line in Coconut source)
        return x  #281 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #282 (line in Coconut source)
        if TYPE_CHECKING:  #282 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #282 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #282 (line in Coconut source)
            _coconut_match_set_name_go_on = _coconut.unmatched  #282 (line in Coconut source)
            action = _coconut.unmatched  #282 (line in Coconut source)
            go_on = _coconut.unmatched  #282 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Wait):  #282 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Wait and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Wait, '_Wait', 2)  #282 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #282 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_20[0]  #282 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_match_temp_20[1]  #282 (line in Coconut source)
                _coconut_case_match_check_0 = True  #282 (line in Coconut source)
        if _coconut_case_match_check_0:  #282 (line in Coconut source)
            action = _coconut_match_set_name_action  #282 (line in Coconut source)
            go_on = _coconut_match_set_name_go_on  #282 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #282 (line in Coconut source)
            return _coconut_tail_call_of((bind))(action, (lambda x: _monadically(p, go_on(x))))  #282 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #280 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Done) or _coconut.isinstance(_coconut_case_match_to_0, _Wait):  #280 (line in Coconut source)
                _coconut.match_already_handled()  #280 (line in Coconut source)
            else:  #280 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #280 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #280 (line in Coconut source)

    raise _coconut_MatchError('match r:', _coconut_case_match_to_0)  #280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #279 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _monadically(p: Parser[T.Any], r: _Result) -> T.Any:  #285 (line in Coconut source)
    """The same, when the result has to be an action."""  #286 (line in Coconut source)
    _coconut_case_match_to_1 = r  #287 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #288 (line in Coconut source)
    if TYPE_CHECKING:  #288 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #288 (line in Coconut source)
        x = _coconut.unmatched  #288 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Done):  #288 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Done and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Done, '_Done', 1)  #288 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #288 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_21[0]  #288 (line in Coconut source)
            _coconut_case_match_check_1 = True  #288 (line in Coconut source)
    if _coconut_case_match_check_1:  #288 (line in Coconut source)
        x = _coconut_match_set_name_x  #288 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #288 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x)  #288 (line in Coconut source)
    if TYPE_CHECKING:  #289 (line in Coconut source)
        assert not _coconut.isinstance(r, _Done)  #289 (line in Coconut source)
    return _coconut_tail_call_of(_finished)(p, r)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_monadically)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def _next(p: Parser[T.Any], stack: _Stack, tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]], at: int) -> _Result:  #292 (line in Coconut source)
    """
    happyNewToken
    """  #295 (line in Coconut source)
    if tokens is None:  #296 (line in Coconut source)
        return _Wait(p.lexer[0], (lambda t: _with_token(p, stack, None, at, t, t == p.lexer[1])))  #296 (line in Coconut source)
    if at < len(tokens):  #297 (line in Coconut source)
        return _coconut_tail_call_of(_with_token)(p, stack, tokens, at, tokens[at], False)  #297 (line in Coconut source)
    return _coconut_tail_call_of(_go)(p, stack, tokens, at, None, EOF, None, stack)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #292 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _with_token(  #302 (line in Coconut source)
    p: Parser[T.Any],  #303 (line in Coconut source)
    stack: _Stack,  #304 (line in Coconut source)
    tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]],  #305 (line in Coconut source)
    at: int,  #306 (line in Coconut source)
    token: T.Any,  #307 (line in Coconut source)
    end: bool  #308 (line in Coconut source)
    ) -> _Result:  #309 (line in Coconut source)
    _coconut_where_kind_0, _coconut_where_value_0 = (EOF, token) if end else _kind_of(p, token)  #311 (line in Coconut source)


    return _coconut_tail_call_of(_go)(p, stack, tokens, at, token, _coconut_where_kind_0, _coconut_where_value_0, stack)  #310 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_token)  #302 (line in Coconut source)


def _kind_of(p: Parser[T.Any], token: T.Any) -> (_coconut.typing.Tuple[str, T.Any]):  #314 (line in Coconut source)
    """What a token is called, and its value."""  #315 (line in Coconut source)
    return next((  #316 (line in Coconut source)
            (s.kind, found[0])  #318 (line in Coconut source)
            for s in p.specs  #319 (line in Coconut source)
            for found in [s.test(token),]  #320 (line in Coconut source)
            if found is not None),  #321 (line in Coconut source)
        ("", token))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind_of)  #314 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _go(  #327 (line in Coconut source)
    p: Parser[T.Any],  #328 (line in Coconut source)
    stack: _Stack,  #329 (line in Coconut source)
    tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]],  #330 (line in Coconut source)
    at: int,  #331 (line in Coconut source)
    token: T.Any,  #332 (line in Coconut source)
    kind: str,  #333 (line in Coconut source)
    value: T.Any,  #334 (line in Coconut source)
    before: _Stack  #335 (line in Coconut source)
    ) -> _Result:  #336 (line in Coconut source)
    """
    happyDoAction
    -- before is the stack from when the token was read, from which to see what
    --  could have been there instead of it
    """  #341 (line in Coconut source)
    state = stack[0]  #342 (line in Coconut source)
    act = p.rows[state].get(kind, p.defaults[state])  #343 (line in Coconut source)
    if act is None:  #344 (line in Coconut source)
        return _coconut_tail_call_of(_failed)(p, stack, tokens, at, token, kind, value, before)  #345 (line in Coconut source)
    if act >= 0:  #346 (line in Coconut source)
        return _coconut_tail_call_of(_next)(p, (act, value, stack), tokens, at + 1)  #347 (line in Coconut source)
    if act == -1:  #348 (line in Coconut source)
        return _Done(stack[1])  #349 (line in Coconut source)
    rule = p.rules[-1 - act]  #350 (line in Coconut source)
    below, values = _popped(stack, rule.size, ())  #351 (line in Coconut source)
    given = [values[i] for i in rule.given]  #352 (line in Coconut source)
    to = p.gotos[below[0]][rule.name]  #353 (line in Coconut source)
    if (_coconut.isinstance)(rule.action, _Monadic):  #354 (line in Coconut source)
        func, looks, again = rule.action  #355 (line in Coconut source)
        return _Wait(  #356 (line in Coconut source)
            func(token, *given) if looks else func(*given), (  #357 (line in Coconut source)
                (lambda x: _next(p, (to, x, below), tokens, at)) if again  #359 (line in Coconut source)
                else (  #360 (line in Coconut source)
                    lambda x: _go(p, (to, x, below), tokens, at, token, kind, value, before))))  #361 (line in Coconut source)
    return _coconut_tail_call_of(_go)(  #365 (line in Coconut source)
        p, (to, rule.action(*given), below), tokens, at, token, kind, value, before)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go)  #327 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _popped(stack: _Stack, n: int, done: _coconut.typing.Sequence[T.Any]) -> (_coconut.typing.Tuple[_Stack, _coconut.typing.Sequence[T.Any]]):  #370 (line in Coconut source)
    while True:  #370 (line in Coconut source)
        if n == 0:  #371 (line in Coconut source)
            return (stack, done)  #371 (line in Coconut source)
        try:  #371 (line in Coconut source)
            _coconut_tre_check_0 = _popped is _coconut_recursive_func_0  #371 (line in Coconut source)
        except _coconut.NameError:  #371 (line in Coconut source)
            _coconut_tre_check_0 = False  #371 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #371 (line in Coconut source)
            (stack, n, done,) = (stack[2], n - 1, (stack[1], *done),)  #371 (line in Coconut source)
            continue  #371 (line in Coconut source)
        else:  #371 (line in Coconut source)
            return _coconut_tail_call_of(_popped)(stack[2], n - 1, (stack[1], *done))  #371 (line in Coconut source)
        return None  #370 (line in Coconut source)





_coconut_recursive_func_0 = _popped  #370 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_popped)  #370 (line in Coconut source)


# Errors:
@_coconut_tco  #377 (line in Coconut source)
def _failed(  #377 (line in Coconut source)
    p: Parser[T.Any],  #378 (line in Coconut source)
    stack: _Stack,  #379 (line in Coconut source)
    tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]],  #380 (line in Coconut source)
    at: int,  #381 (line in Coconut source)
    token: T.Any,  #382 (line in Coconut source)
    kind: str,  #383 (line in Coconut source)
    value: T.Any,  #384 (line in Coconut source)
    before: _Stack  #385 (line in Coconut source)
    ) -> _Result:  #386 (line in Coconut source)
    """
    happyFail
    -- looks for a rule that says error, or else says what's wrong, and looks
    --  for one that says catch
    """  #391 (line in Coconut source)
    _coconut_where_rest_0 = (  #404 (line in Coconut source)
        tokens[at:] if tokens is not None  #405 (line in Coconut source)
        else [] if kind == EOF  #406 (line in Coconut source)
        else [token,])  #407 (line in Coconut source)
    _coconut_where_expected_0 = [  #409 (line in Coconut source)
        t[1:-1] for t in p.tables.grammar.tokens if _would_shift(p, before, t)]  #410 (line in Coconut source)


    _coconut_case_match_to_2 = _fixed(p, stack)  #392 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #393 (line in Coconut source)
    if TYPE_CHECKING:  #393 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #393 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, _Stuck):  #393 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, _Stuck, '_Stuck', 0)  # type: _coconut_matched_fields  #393 (line in Coconut source)
        if _coconut_match_temp_22 is not None:  #393 (line in Coconut source)
            _coconut_case_match_check_2 = True  #393 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #393 (line in Coconut source)
        return _coconut_tail_call_of(_ended)(p, (  #393 (line in Coconut source)
            p.onError(_coconut_where_rest_0, _coconut_where_expected_0) if p.report is None  #394 (line in Coconut source)
            else p.report(  #395 (line in Coconut source)
                _coconut_where_rest_0, _coconut_where_expected_0, lambda: _finished(p, _resumed(p, stack, tokens, at, token, kind, value)))))  #398 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #401 (line in Coconut source)
        if TYPE_CHECKING:  #401 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #401 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #401 (line in Coconut source)
            x = _coconut.unmatched  #401 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Accepted):  #401 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_2, _Accepted, '_Accepted', 1)  # type: _coconut_matched_fields  #401 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #401 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23[0]  #401 (line in Coconut source)
                _coconut_case_match_check_2 = True  #401 (line in Coconut source)
        if _coconut_case_match_check_2:  #401 (line in Coconut source)
            x = _coconut_match_set_name_x  #401 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #401 (line in Coconut source)
            return _Done(x)  #401 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #402 (line in Coconut source)
            _coconut_match_set_name_to = _coconut.unmatched  #402 (line in Coconut source)
            to = _coconut.unmatched  #402 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Shifted):  #402 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_2, _Shifted, '_Shifted', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #402 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_match_temp_24[0]  #402 (line in Coconut source)
                _coconut_case_match_check_2 = True  #402 (line in Coconut source)
        if _coconut_case_match_check_2:  #402 (line in Coconut source)
            to = _coconut_match_set_name_to  #402 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #402 (line in Coconut source)
            return _coconut_tail_call_of(_go)(p, to, tokens, at, token, kind, value, to)  #402 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #392 (line in Coconut source)
        if TYPE_CHECKING:  #392 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #392 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(_Stuck, 0)[0] or _Stuck) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(_Accepted, 1)[0] or _Accepted) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(_Shifted, 1)[0] or _Shifted):  #392 (line in Coconut source)
                _coconut.match_already_handled()  #392 (line in Coconut source)
            else:  #392 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #392 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #392 (line in Coconut source)

    raise _coconut_MatchError('match _fixed(p, stack):', _coconut_case_match_to_2)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #377 (line in Coconut source)


def _ended(p: Parser[T.Any], result: T.Any) -> _Result:  #414 (line in Coconut source)
    return (_Done(result) if p.lexer is None else _Wait(result, _Done))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ended)  #414 (line in Coconut source)


class _coconut_union__Fixed(_coconut.union_base):  #419 (line in Coconut source)
    """Whether a rule's error was there."""  #420 (line in Coconut source)
    __slots__ = ()  #419 (line in Coconut source)
    if TYPE_CHECKING:  #419 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Stuck], _coconut.typing.Type[_Accepted], _coconut.typing.Type[_Shifted]], ...]]'  #419 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Fixed]]'  #419 (line in Coconut source)
    else:  #419 (line in Coconut source)
        _coconut_union_variants = ('_Stuck', '_Accepted', '_Shifted')  #419 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Fixed = _coconut.class_named(_coconut_py_str('_Fixed'))(_coconut_union__Fixed)  #419 (line in Coconut source)
class _Stuck(_coconut_union__Fixed, _coconut.collections.namedtuple("_Stuck", ()), _coconut.union_variant):  #421 (line in Coconut source)
    __slots__ = ()  #421 (line in Coconut source)
    _coconut_is_data = True  #421 (line in Coconut source)
    __match_args__ = ()  #421 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #421 (line in Coconut source)
    def __eq__(self, other):  #421 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #421 (line in Coconut source)
    def __hash__(self):  #421 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #421 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #421 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #421 (line in Coconut source)

class _Accepted(_coconut_union__Fixed, _coconut.NamedTuple("_Accepted", [("value", 'T.Any')]), _coconut.union_variant):  #422 (line in Coconut source)
    __slots__ = ()  #422 (line in Coconut source)
    _coconut_is_data = True  #422 (line in Coconut source)
    __match_args__ = ('value',)  #422 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #422 (line in Coconut source)
    def __eq__(self, other):  #422 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #422 (line in Coconut source)
    def __hash__(self):  #422 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #422 (line in Coconut source)
    if not TYPE_CHECKING:  #422 (line in Coconut source)
        value: T.Any  #422 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #422 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #422 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #422 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #422 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #422 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #422 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #422 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #422 (line in Coconut source)
class _Shifted(_coconut_union__Fixed, _coconut.NamedTuple("_Shifted", [("stack", '_Stack')]), _coconut.union_variant):  #423 (line in Coconut source)
    __slots__ = ()  #423 (line in Coconut source)
    _coconut_is_data = True  #423 (line in Coconut source)
    __match_args__ = ('stack',)  #423 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #423 (line in Coconut source)
    def __eq__(self, other):  #423 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #423 (line in Coconut source)
    def __hash__(self):  #423 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #423 (line in Coconut source)
    if not TYPE_CHECKING:  #423 (line in Coconut source)
        stack: _Stack  #423 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #423 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #423 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #423 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #423 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #423 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stack,) = _coconut.data_field_getters(1)  #423 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #423 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stack',))  #423 (line in Coconut source)


if TYPE_CHECKING:  #419 (line in Coconut source)
    _Fixed: _coconut.typing.TypeAlias = _Stuck | _Accepted | _Shifted  #419 (line in Coconut source)
else:  #419 (line in Coconut source)
    _coconut_union__Fixed.__union_variants__ = (_Stuck, _Accepted, _Shifted)  #419 (line in Coconut source)
    _coconut_union__Fixed.__union__ = _coconut_union__Fixed  #419 (line in Coconut source)
    _Fixed = _coconut_union__Fixed  #419 (line in Coconut source)

@_coconut_tco  #426 (line in Coconut source)
def _fixed(p: Parser[T.Any], stack: _Stack) -> _Fixed:  #426 (line in Coconut source)
    """
    happyTryFixup
    -- only rules with ordinary actions can end here
    """  #430 (line in Coconut source)
    state = stack[0]  #431 (line in Coconut source)
    act = p.rows[state].get(ERROR, p.defaults[state])  #432 (line in Coconut source)
    if act is None:  #433 (line in Coconut source)
        return _Stuck()  #434 (line in Coconut source)
    if act >= 0:  #435 (line in Coconut source)
        return _Shifted((act, None, stack))  #436 (line in Coconut source)
    if act == -1:  #437 (line in Coconut source)
        return _Accepted(stack[1])  #438 (line in Coconut source)
    rule = p.rules[-1 - act]  #439 (line in Coconut source)
    if (_coconut.isinstance)(rule.action, _Monadic):  #440 (line in Coconut source)
        return _Stuck()  #441 (line in Coconut source)
    below, values = _popped(stack, rule.size, ())  #442 (line in Coconut source)
    return _coconut_tail_call_of(_fixed)(  #443 (line in Coconut source)
        p, (  #444 (line in Coconut source)
            p.gotos[below[0]][rule.name],  #446 (line in Coconut source)
            rule.action(*(values[i] for i in rule.given)),  #447 (line in Coconut source)
            below))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed)  #426 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def _would_shift(p: Parser[T.Any], stack: _Stack, kind: str) -> bool:  #453 (line in Coconut source)
    """Could this token come next? That takes ending rules, but not their actions."""  #454 (line in Coconut source)
    while True:  #453 (line in Coconut source)
        _coconut_where_act_0 = p.rows[stack[0]].get(kind, p.defaults[stack[0]])  #460 (line in Coconut source)


        if _coconut_where_act_0 is None:  #455 (line in Coconut source)
            return False  #455 (line in Coconut source)
        if TYPE_CHECKING:  #455 (line in Coconut source)
            return _coconut_where_act_0 >= -1 or _would_shift(p, _reduced(p, stack, _coconut_where_act_0), kind)  #458 (line in Coconut source)
        else:  #458 (line in Coconut source)
            _coconut_tail_operand_0 = _coconut_where_act_0 >= -1  #458 (line in Coconut source)
            if _coconut_tail_operand_0:  #458 (line in Coconut source)
                return _coconut_tail_operand_0  #458 (line in Coconut source)
            try:  #458 (line in Coconut source)
                _coconut_tre_check_0 = _would_shift is _coconut_recursive_func_1  #458 (line in Coconut source)
            except _coconut.NameError:  #458 (line in Coconut source)
                _coconut_tre_check_0 = False  #458 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #458 (line in Coconut source)
                (p, stack, kind,) = (p, _reduced(p, stack, _coconut_where_act_0), kind,)  #458 (line in Coconut source)
                continue  #458 (line in Coconut source)
            else:  #458 (line in Coconut source)
                return _coconut_tail_call_of(_would_shift)(p, _reduced(p, stack, _coconut_where_act_0), kind)  #458 (line in Coconut source)
        return None  #453 (line in Coconut source)

_coconut_recursive_func_1 = _would_shift  #453 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_would_shift)  #453 (line in Coconut source)


def _reduced(p: Parser[T.Any], stack: _Stack, act: int) -> _Stack:  #463 (line in Coconut source)
    """
    happySimulateReduce
    """  #466 (line in Coconut source)
    _coconut_where_rule_0 = p.rules[-1 - act]  #468 (line in Coconut source)
    _coconut_where_below_0, _coconut_where___0 = _popped(stack, _coconut_where_rule_0.size, ())  #469 (line in Coconut source)


    return (p.gotos[_coconut_where_below_0[0]][_coconut_where_rule_0.name], None, _coconut_where_below_0)  #467 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reduced)  #463 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def _resumed(  #472 (line in Coconut source)
    p: Parser[T.Any],  #473 (line in Coconut source)
    stack: _Stack,  #474 (line in Coconut source)
    tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]],  #475 (line in Coconut source)
    at: int,  #476 (line in Coconut source)
    token: T.Any,  #477 (line in Coconut source)
    kind: str,  #478 (line in Coconut source)
    value: T.Any  #479 (line in Coconut source)
    ) -> _Result:  #480 (line in Coconut source)
    """
    happyResume
    -- goes past tokens until there's one that can come after a catch in some
    --  state that it's been in, the last one first
    """  #485 (line in Coconut source)
    _coconut_where_frames_0 = [  #491 (line in Coconut source)
        (act, None, s) for s in _distinct(_stacks(stack))  #492 (line in Coconut source)
        for act in [p.rows[s[0]].get(CATCH),] if act is not None and act >= 0]  #493 (line in Coconut source)


    if not _coconut_where_frames_0:  #487 (line in Coconut source)
        return _coconut_tail_call_of(_ended)(p, p.onError([], []))  #487 (line in Coconut source)
    return _coconut_tail_call_of(_discarding)(p, _coconut_where_frames_0, tokens, at, token, kind, value)  #489 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resumed)  #472 (line in Coconut source)


def _stacks(stack: _Stack) -> T.List[_Stack]:  #497 (line in Coconut source)
    """A stack, and all of those below."""  #498 (line in Coconut source)
    return [*takewhile((lambda s: s is not None), iterate(lambda s: None if s is None else s[2], stack)),]  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stacks)  #497 (line in Coconut source)


def _distinct(stacks: _coconut.typing.Sequence[_Stack]) -> T.List[_Stack]:  #502 (line in Coconut source)
    """The last one in each state."""  #503 (line in Coconut source)
    return [  #504 (line in Coconut source)
        s  #505 (line in Coconut source)
        for s, seen in zip(stacks, scan(lambda so_far, s: so_far | {s[0]}, stacks, _coconut.frozenset()))  #506 (line in Coconut source)
        if s[0] not in seen]  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_distinct)  #502 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def _discarding(  #511 (line in Coconut source)
    p: Parser[T.Any],  #512 (line in Coconut source)
    frames: _coconut.typing.Sequence[_Stack],  #513 (line in Coconut source)
    tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]],  #514 (line in Coconut source)
    at: int,  #515 (line in Coconut source)
    token: T.Any,  #516 (line in Coconut source)
    kind: str,  #517 (line in Coconut source)
    value: T.Any  #518 (line in Coconut source)
    ) -> _Result:  #519 (line in Coconut source)
    found = next((s for s in frames if _would_shift(p, s, kind)), None)  #520 (line in Coconut source)
    if found is not None:  #521 (line in Coconut source)
        return _coconut_tail_call_of(_go)(p, found, tokens, at, token, kind, value, found)  #522 (line in Coconut source)
    if kind == EOF:  #523 (line in Coconut source)
        return _coconut_tail_call_of(_ended)(p, p.onError([], []))  #524 (line in Coconut source)
    if tokens is None:  #525 (line in Coconut source)
        return _Wait(p.lexer[0], lambda t: _discarding(  #526 (line in Coconut source)
            p, frames, None, at, t, *((EOF, t) if t == p.lexer[1] else _kind_of(p, t))))  #527 (line in Coconut source)
    if at + 1 >= len(tokens):  #529 (line in Coconut source)
        return _coconut_tail_call_of(_discarding)(p, frames, tokens, at + 1, None, EOF, None)  #530 (line in Coconut source)
    return _coconut_tail_call_of(_discarding)(  #531 (line in Coconut source)
        p, frames, tokens, at + 1, tokens[at + 1], *_kind_of(p, tokens[at + 1]))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discarding)  #511 (line in Coconut source)


__all__ = [  #536 (line in Coconut source)
    "happy",  #537 (line in Coconut source)
    "happyError",  #538 (line in Coconut source)
    "left",  #539 (line in Coconut source)
    "monadic",  #540 (line in Coconut source)
    "monadicAgain",  #541 (line in Coconut source)
    "monadicToken",  #542 (line in Coconut source)
    "nonassoc",  #543 (line in Coconut source)
    "Parser",  #544 (line in Coconut source)
    "right",  #545 (line in Coconut source)
    "Rules"]  #546 (line in Coconut source)
