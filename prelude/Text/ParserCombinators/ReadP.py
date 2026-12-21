#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3e1d726c

# Compiled with Coconut version 3.3.1-post_dev20
# This file was compiled from ../../../prelude-source/Text/ParserCombinators/ReadP.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.ParserCombinators.ReadP: a parallel ("list of successes") parser
combinator library.

ReadP is a Functor, Applicative, Monad, MonadFail, and Alternative
(where (<|>) is symmetric choice, like (+++)), so it works with
do notation and all the generic combinators. Parse with readP_to_S:

    from prelude.Text.ParserCombinators.ReadP import *
    from prelude import operator <$>
    number = (int <$> munch1(str.isdigit))
    readP_to_S(sepBy(number, char(",")) <* eof, "1,22,333")  # [([1, 22, 333], "")]

(+++) and (<++) are available as custom operators. Note that (+++)
shares its name with Control.Arrow's; import whichever you need.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev20', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

from prelude.base.classes import asTypeOf  #20 (line in Coconut source)
from prelude.base.classes import Polymorphic  #20 (line in Coconut source)


#: the state a parser runs on: the whole input and the current position
if TYPE_CHECKING:  #24 (line in Coconut source)
    Input: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[str, int])'  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    Input = _coconut_type_alias('Input', '(_coconut.typing.Tuple[str, int])', _coconut.globals())  #24 (line in Coconut source)


#: the results of running a parser: each result and the position after it
if TYPE_CHECKING:  #27 (line in Coconut source)
    Results: _coconut.typing.TypeAlias = 'T.List[(_coconut.typing.Tuple[T.Any, int])]'  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    Results = _coconut_type_alias('Results', 'T.List[(_coconut.typing.Tuple[T.Any, int])]', _coconut.globals())  #27 (line in Coconut source)



class ReadP(_coconut.typing.NamedTuple("ReadP", [("run", '_coconut.typing.Callable[[str, int], Results]')])):  #30 (line in Coconut source)
    """
    data ReadP a
    -- ReadP(run) wraps a function from the input and a position to the
    --  list of all (result, new position) parses
    """  #35 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('run',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

    @staticmethod  #36 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def __pure__(x: T.Any) -> ReadP:  #37 (line in Coconut source)
        return _coconut_tail_call_of(ReadP)(lambda s, i: [(x, i),])  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> ReadP:  #39 (line in Coconut source)
        return _coconut_tail_call_of(ReadP)(lambda s, i: [(func(a), j) for a, j in self.run(s, i)])  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __ap__(self, other: T.Any) -> ReadP:  #42 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda f: asReadP(other).__fmap__(f))  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> ReadP:  #45 (line in Coconut source)
        return _coconut_tail_call_of(ReadP)(lambda s, i: [r for a, j in self.run(s, i) for r in asReadP(func(a)).run(s, j)])  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __fail__(msg: str) -> ReadP:  #49 (line in Coconut source)
        return pfail  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __empty__() -> ReadP:  #52 (line in Coconut source)
        return pfail  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __alt__(self, other: T.Any) -> ReadP:  #54 (line in Coconut source)
        return _coconut_tail_call_of((choice2))(self, asReadP(other))  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __many__(self) -> ReadP:  #56 (line in Coconut source)
        return _coconut_tail_call_of(many)(self)  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __some__(self) -> ReadP:  #58 (line in Coconut source)
        return _coconut_tail_call_of(many1)(self)  #58 (line in Coconut source)


    def __repr__(self) -> str:  #60 (line in Coconut source)
        return "<ReadP>"  #60 (line in Coconut source)


#: pfail :: ReadP a
#: -- always fails

pfail: ReadP = ReadP(lambda s, i: [])  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def asReadP(p: T.Any) -> ReadP:  #68 (line in Coconut source)
        """
    asReadP :: ReadP a -> ReadP a
    -- resolves placeholders like pure(x) and empty to ReadP
    """  #68 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    @_coconut_mark_as_match  #72 (line in Coconut source)
    def asReadP(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
        """
    asReadP :: ReadP a -> ReadP a
    -- resolves placeholders like pure(x) and empty to ReadP
    """  #68 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #68 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #68 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #68 (line in Coconut source)
        if TYPE_CHECKING:  #68 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #68 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #68 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #74 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                p = _coconut_sentinel  #74 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #74 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, ReadP):  #74 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_0  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #74 (line in Coconut source)
                    p = _coconut_match_set_name_p  #74 (line in Coconut source)

            if _coconut_match_check_0:  #74 (line in Coconut source)

                    return p  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #75 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                p = _coconut_sentinel  #75 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #75 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, Polymorphic):  #75 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_1  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #75 (line in Coconut source)
                    p = _coconut_match_set_name_p  #75 (line in Coconut source)

            if _coconut_match_check_0:  #75 (line in Coconut source)

                    return _coconut_tail_call_of(T.cast)(ReadP, (asTypeOf)(p, pfail))  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                p = _coconut_sentinel  #76 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #76 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #76 (line in Coconut source)
                    p = _coconut_match_set_name_p  #76 (line in Coconut source)

            if _coconut_match_check_0:  #76 (line in Coconut source)

                    raise TypeError("expected a ReadP parser, got {_coconut_format_0!r}".format(_coconut_format_0=(p)))  #77 (line in Coconut source)



        if _coconut_match_check_0 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asReadP:', _coconut_match_args)  #68 (line in Coconut source)




def readP_to_S(p: T.Any, s: str) -> T.List[(_coconut.typing.Tuple[T.Any, str])]:  #80 (line in Coconut source)
    """
    readP_to_S :: ReadP a -> ReadS a
    -- all parses of s, with the unconsumed input; parses that consume
    --  less come first, as in Haskell
    """  #85 (line in Coconut source)
    return [(a, s[j:]) for a, j in sorted(asReadP(p).run(s, 0), key=_coconut.operator.itemgetter((1)))]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readP_to_S)  #80 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def readS_to_P(func: _coconut.typing.Callable[[str], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, str])]]) -> ReadP:  #89 (line in Coconut source)
    """
    readS_to_P :: ReadS a -> ReadP a
    -- converts a ReadS parser (like reads) into a ReadP
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: [(a, len(s) - len(rest)) for a, rest in func(s[i:])])  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readS_to_P)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def readP_to_Maybe(p: T.Any, s: str) -> T.Any:  #97 (line in Coconut source)
    """
    readP_to_Maybe :: ReadP a -> String -> Maybe a
    -- the unique complete parse of s, if there is exactly one (like
    --  Text.Read.readMaybe; not in Haskell's ReadP)
    """  #102 (line in Coconut source)
    from prelude.base.types import Just  #103 (line in Coconut source)
    from prelude.base.types import nothing  #103 (line in Coconut source)
    complete = [a for a, j in asReadP(p).run(s, 0) if j == len(s)]  #104 (line in Coconut source)
    if len(complete) == 1:  #105 (line in Coconut source)
        return _coconut_tail_call_of(Just)(complete[0])  #105 (line in Coconut source)
    return nothing  #105 (line in Coconut source)


# Primitive parsers:

#: get :: ReadP Char
#: -- consumes and returns the next character; fails at the end of input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(readP_to_Maybe)  #97 (line in Coconut source)


get: ReadP = ReadP(lambda s, i: [(s[i], i + 1),] if i < len(s) else [])  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)

#: look :: ReadP String
#: -- returns the rest of the input without consuming it
look: ReadP = ReadP(lambda s, i: [(s[i:], i),])  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)

#: eof :: ReadP ()
#: -- succeeds only at the end of the input
eof: ReadP = ReadP(lambda s, i: [((), i),] if i >= len(s) else [])  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def choice2(p: ReadP, q: ReadP) -> ReadP:  #123 (line in Coconut source)
    """
    (+++) :: ReadP a -> ReadP a -> ReadP a
    -- symmetric choice: all the parses of both p and q
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: p.run(s, i) + q.run(s, i))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice2)  #123 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def leftChoice(p: ReadP, q: ReadP) -> ReadP:  #131 (line in Coconut source)
    """
    (<++) :: ReadP a -> ReadP a -> ReadP a
    -- left-biased choice: q's parses only if p has none
    """  #135 (line in Coconut source)

    @_coconut_tco  #137 (line in Coconut source)
    def run(s: str, i: int) -> Results:  #137 (line in Coconut source)
        results = p.run(s, i)  #138 (line in Coconut source)
        if results:  #139 (line in Coconut source)
            return results  #139 (line in Coconut source)
        return _coconut_tail_call_of(q.run)(s, i)  #139 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"str": lambda: str, "int": lambda: int, "Results": lambda: Results})  #137 (line in Coconut source)


    return _coconut_tail_call_of(ReadP)(run)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftChoice)  #131 (line in Coconut source)


_coconut_op_U2b_U2b_U2b = choice2  #146 (line in Coconut source)
_coconut_op_U3c_U2b_U2b = leftChoice  #147 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def gather(p: ReadP) -> ReadP:  #150 (line in Coconut source)
    """
    gather :: ReadP a -> ReadP (String, a)
    -- also returns the input that p consumed
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: [((s[i:j], a), j) for a, j in p.run(s, i)])  #155 (line in Coconut source)


# Character and string parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gather)  #150 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> ReadP:  #161 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> ReadP Char
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: [(s[i], i + 1),] if i < len(s) and pred(s[i]) else [])  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def char(c: str) -> ReadP:  #168 (line in Coconut source)
    """
    char :: Char -> ReadP Char
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)((_coconut_complex_partial(_coconut.operator.eq, {1: c}, 2, ())))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def string(target: str) -> ReadP:  #175 (line in Coconut source)
    """
    string :: String -> ReadP String
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: [(target, i + len(target)),] if s.startswith(target, i) else [])  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #175 (line in Coconut source)


def _munch_end(pred: _coconut.typing.Callable[[str], bool], s: str, i: int) -> int:  #182 (line in Coconut source)
    j = next((k for k in range(i, len(s)) if not pred(s[k])), len(s))  #183 (line in Coconut source)
    return j  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_munch_end)  #182 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def munch(pred: _coconut.typing.Callable[[str], bool]) -> ReadP:  #187 (line in Coconut source)
    """
    munch :: (Char -> Bool) -> ReadP String
    -- greedily consumes zero or more characters satisfying pred (with only
    --  one result: the longest)
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: (lambda j: [(s[i:j], j),])(_munch_end(pred, s, i)))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(munch)  #187 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def munch1(pred: _coconut.typing.Callable[[str], bool]) -> ReadP:  #196 (line in Coconut source)
    """
    munch1 :: (Char -> Bool) -> ReadP String
    -- greedily consumes one or more characters satisfying pred
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: (lambda j: [(s[i:j], j),] if j > i else [])(_munch_end(pred, s, i)))  #201 (line in Coconut source)


#: skipSpaces :: ReadP ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(munch1)  #196 (line in Coconut source)


skipSpaces: ReadP = (munch(str.isspace)).__fmap__(lambda _: ())  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)


# Combinators:


@_coconut_tco  #211 (line in Coconut source)
def choice(ps: _coconut.typing.Iterable[ReadP]) -> ReadP:  #211 (line in Coconut source)
    """
    choice :: [ReadP a] -> ReadP a
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(((lambda qs: ReadP(lambda s, i: [r for q in qs for r in q.run(s, i)]))))((tuple)(ps))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #211 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _repeat(p: ReadP, s: str, i: int, at_least: int, at_most: _coconut.typing.Union[int, None]) -> Results:  #222 (line in Coconut source)
    """All the parses of p repeated between at_least and at_most times,
    breadth-first (so without deep recursion)."""  #224 (line in Coconut source)

    @_coconut_tco  #226 (line in Coconut source)
    def step(frontier: T.List[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], int])], n: int, found: Results) -> Results:  #226 (line in Coconut source)
        while True:  #226 (line in Coconut source)
            new_found = found + [(list(xs), j) for xs, j in frontier] if n >= at_least else found  #227 (line in Coconut source)
            if not frontier or (at_most is not None and n >= at_most):  #228 (line in Coconut source)
                return new_found  #229 (line in Coconut source)
            next_frontier = [(xs + (a,), k) for xs, j in frontier for a, k in p.run(s, j) if k > j]  #230 (line in Coconut source)
            try:  #237 (line in Coconut source)
                _coconut_tre_check_0 = step is _coconut_recursive_func_0  #237 (line in Coconut source)
            except _coconut.NameError:  #237 (line in Coconut source)
                _coconut_tre_check_0 = False  #237 (line in Coconut source)
            if _coconut_tre_check_0:  #237 (line in Coconut source)
                (frontier, n, found,) = (next_frontier, n + 1, new_found,)  #237 (line in Coconut source)
                continue  #237 (line in Coconut source)
            else:  #237 (line in Coconut source)
                return _coconut_tail_call_of(step)(next_frontier, n + 1, new_found)  #237 (line in Coconut source)
            return None  #226 (line in Coconut source)

    _coconut_recursive_func_0 = step  #226 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Results": lambda: Results})  #226 (line in Coconut source)


    return _coconut_tail_call_of(step)([((), i),], 0, [])  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeat)  #222 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def count(n: int, p: ReadP) -> ReadP:  #242 (line in Coconut source)
    """
    count :: Int -> ReadP a -> ReadP [a]
    -- exactly n repetitions of p
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: _repeat(p, s, i, n, n))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #242 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def many(p: ReadP) -> ReadP:  #250 (line in Coconut source)
    """
    many :: ReadP a -> ReadP [a]
    -- zero or more repetitions of p (all of the possible parses)
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: _repeat(p, s, i, 0, None))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #250 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def many1(p: ReadP) -> ReadP:  #258 (line in Coconut source)
    """
    many1 :: ReadP a -> ReadP [a]
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: _repeat(p, s, i, 1, None))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #258 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def skipMany(p: ReadP) -> ReadP:  #265 (line in Coconut source)
    """
    skipMany :: ReadP a -> ReadP ()
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(lambda _: ())  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def skipMany1(p: ReadP) -> ReadP:  #272 (line in Coconut source)
    """
    skipMany1 :: ReadP a -> ReadP ()
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(many1(p).__fmap__)(lambda _: ())  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def between(opening: ReadP, closing: ReadP, p: ReadP) -> ReadP:  #279 (line in Coconut source)
    """
    between :: ReadP open -> ReadP close -> ReadP a -> ReadP a
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(opening.__bind__)(lambda _: p.__bind__(lambda x: closing.__fmap__(lambda _: x)))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #279 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def option(default: T.Any, p: ReadP) -> ReadP:  #286 (line in Coconut source)
    """
    option :: a -> ReadP a -> ReadP a
    -- p, or default without consuming any input
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(p, ReadP.__pure__(default))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #286 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def optional(p: ReadP) -> ReadP:  #294 (line in Coconut source)
    """
    optional :: ReadP a -> ReadP ()
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(p.__fmap__(lambda _: ()), ReadP.__pure__(()))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #294 (line in Coconut source)


def _cons(x: T.Any, xs: T.List[T.Any]) -> T.List[T.Any]:  #301 (line in Coconut source)
    return [x,] + xs  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons)  #301 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def sepBy1(p: ReadP, sep: ReadP) -> ReadP:  #304 (line in Coconut source)
    """
    sepBy1 :: ReadP a -> ReadP sep -> ReadP [a]
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: many(sep.__bind__(lambda _: p)).__fmap__(_coconut_partial(_cons, x)))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #304 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def sepBy(p: ReadP, sep: ReadP) -> ReadP:  #311 (line in Coconut source)
    """
    sepBy :: ReadP a -> ReadP sep -> ReadP [a]
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(sepBy1(p, sep), ReadP.__pure__([]))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #311 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def endBy1(p: ReadP, sep: ReadP) -> ReadP:  #318 (line in Coconut source)
    """
    endBy1 :: ReadP a -> ReadP sep -> ReadP [a]
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(many1)(p.__bind__(lambda x: sep.__fmap__(lambda _: x)))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def endBy(p: ReadP, sep: ReadP) -> ReadP:  #325 (line in Coconut source)
    """
    endBy :: ReadP a -> ReadP sep -> ReadP [a]
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(many)(p.__bind__(lambda x: sep.__fmap__(lambda _: x)))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #325 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def manyTill(p: ReadP, end: ReadP) -> ReadP:  #332 (line in Coconut source)
    """
    manyTill :: ReadP a -> ReadP end -> ReadP [a]
    -- repetitions of p until end succeeds (end's result is discarded)
    """  #336 (line in Coconut source)

    @_coconut_tco  #338 (line in Coconut source)
    def run(s: str, i: int) -> Results:  #338 (line in Coconut source)
        @_coconut_tco  #339 (line in Coconut source)
        def step(frontier: T.List[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], int])], found: Results) -> Results:  #339 (line in Coconut source)
            while True:  #339 (line in Coconut source)
                if not frontier:  #340 (line in Coconut source)
                    return found  #341 (line in Coconut source)
                new_found = found + [(list(xs), k) for xs, j in frontier for _, k in end.run(s, j)]  #342 (line in Coconut source)
                next_frontier = [(xs + (a,), k) for xs, j in frontier for a, k in p.run(s, j) if k > j]  #343 (line in Coconut source)
                try:  #344 (line in Coconut source)
                    _coconut_tre_check_0 = step is _coconut_recursive_func_1  #344 (line in Coconut source)
                except _coconut.NameError:  #344 (line in Coconut source)
                    _coconut_tre_check_0 = False  #344 (line in Coconut source)
                if _coconut_tre_check_0:  #344 (line in Coconut source)
                    (frontier, found,) = (next_frontier, new_found,)  #344 (line in Coconut source)
                    continue  #344 (line in Coconut source)
                else:  #344 (line in Coconut source)
                    return _coconut_tail_call_of(step)(next_frontier, new_found)  #344 (line in Coconut source)
                return None  #339 (line in Coconut source)

        _coconut_recursive_func_1 = step  #339 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Results": lambda: Results})  #339 (line in Coconut source)


        return _coconut_tail_call_of(step)([((), i),], [])  #346 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"str": lambda: str, "int": lambda: int, "Results": lambda: Results})  #338 (line in Coconut source)


    return _coconut_tail_call_of(ReadP)(run)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #332 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def chainl1(p: ReadP, op: ReadP) -> ReadP:  #351 (line in Coconut source)
    """
    chainl1 :: ReadP a -> ReadP (a -> a -> a) -> ReadP a
    -- one or more p separated by op, combined left-associatively
    """  #355 (line in Coconut source)
    rest = many(op.__bind__(lambda f: p.__fmap__(lambda y: (f, y))))  #356 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: rest.__fmap__(lambda pairs: reduce(lambda acc, fy: fy[0](acc, fy[1]), pairs, x)))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl1)  #351 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def chainr1(p: ReadP, op: ReadP) -> ReadP:  #360 (line in Coconut source)
    """
    chainr1 :: ReadP a -> ReadP (a -> a -> a) -> ReadP a
    -- one or more p separated by op, combined right-associatively
    """  #364 (line in Coconut source)
    rest = many(op.__bind__(lambda f: p.__fmap__(lambda y: (f, y))))  #365 (line in Coconut source)

    def combine(x: T.Any, pairs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #367 (line in Coconut source)
        if not pairs:  #368 (line in Coconut source)
            return x  #369 (line in Coconut source)
        values = [x,] + [y for _, y in pairs]  #370 (line in Coconut source)
        funcs = [f for f, _ in pairs]  #371 (line in Coconut source)
        return reduce(lambda acc, fx: fx[0](fx[1], acc), zip(reversed(funcs), reversed(values[:-1])), values[-1])  #372 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine, None, {"T": lambda: T, "_coconut": lambda: _coconut})  #367 (line in Coconut source)


    return _coconut_tail_call_of(p.__bind__)(lambda x: rest.__fmap__(_coconut_partial(combine, x)))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr1)  #360 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def chainl(p: ReadP, op: ReadP, default: T.Any) -> ReadP:  #381 (line in Coconut source)
    """
    chainl :: ReadP a -> ReadP (a -> a -> a) -> a -> ReadP a
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(chainl1(p, op), ReadP.__pure__(default))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl)  #381 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def chainr(p: ReadP, op: ReadP, default: T.Any) -> ReadP:  #388 (line in Coconut source)
    """
    chainr :: ReadP a -> ReadP (a -> a -> a) -> a -> ReadP a
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(chainr1(p, op), ReadP.__pure__(default))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr)  #388 (line in Coconut source)


__all__ = ["ReadP", "asReadP", "pfail", "readP_to_S", "readS_to_P", "readP_to_Maybe", "get", "look", "eof", "choice2", "leftChoice", "_coconut_op_U2b_U2b_U2b", "_coconut_op_U3c_U2b_U2b", "gather", "satisfy", "char", "string", "munch", "munch1", "skipSpaces", "choice", "count", "many", "many1", "skipMany", "skipMany1", "between", "option", "optional", "sepBy", "sepBy1", "endBy", "endBy1", "manyTill", "chainl", "chainr", "chainl1", "chainr1"]  #395 (line in Coconut source)
