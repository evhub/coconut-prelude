#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1eb29e6d

# Compiled with Coconut version 3.4.0-post_dev10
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
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.classes import Monadic  #21 (line in Coconut source)
from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.base.classes import Polymorphic  #21 (line in Coconut source)


#: the state a parser runs on: the whole input and the current position
if TYPE_CHECKING:  #25 (line in Coconut source)
    Input: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[str, int])'  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Input = _coconut_type_alias('Input', '(_coconut.typing.Tuple[str, int])', _coconut.globals())  #25 (line in Coconut source)


#: the results of running a parser: each result and the position after it
if TYPE_CHECKING:  #28 (line in Coconut source)
    Results: _coconut.typing.TypeAlias = 'T.List[(_coconut.typing.Tuple[T.Any, int])]'  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Results = _coconut_type_alias('Results', 'T.List[(_coconut.typing.Tuple[T.Any, int])]', _coconut.globals())  #28 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #55 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_ReadP(_coconut.typing.Tuple['_coconut.typing.Callable[[str, int], Results]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('run',)  #31 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[str, int], Results]') -> 'ReadP[_coconut.typing.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[str, int], Results]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_ReadP(_coconut.typing.NamedTuple("ReadP", [("run", '_coconut.typing.Callable[[str, int], Results]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class ReadP(_coconut_data_fields_ReadP[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    data ReadP a
    -- ReadP(run) wraps a function from the input and a position to the
    --  list of all (result, new position) parses
    """  #36 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('run',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        run: _coconut.typing.Callable[[str, int], Results]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

    @staticmethod  #37 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ReadP[_coconut_typevar_B_0]:  #38 (line in Coconut source)
        return _coconut_tail_call_of(ReadP)(lambda s, i: [(x, i),])  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ReadP[_coconut_typevar_B_1]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(ReadP)(lambda s, i: [(func(a), j) for a, j in self.run(s, i)])  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __ap__(self, other: T.Any) -> ReadP:  #43 (line in Coconut source)
        return _coconut_tail_call_of(T.cast(ReadP[T.Any], self).__bind__)(lambda f: asReadP(other).__fmap__(f))  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ReadP[_coconut_typevar_B_2]]) -> ReadP[_coconut_typevar_B_2]:  #46 (line in Coconut source)
        return _coconut_tail_call_of(ReadP)(lambda s, i: [r for a, j in self.run(s, i) for r in asReadP(func(a)).run(s, j)])  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __fail__(msg: str) -> ReadP:  #50 (line in Coconut source)
        return pfail  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    def __empty__() -> ReadP:  #53 (line in Coconut source)
        return pfail  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __alt__(self, other: ReadP[_coconut_typevar_B_3]) -> ReadP[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #55 (line in Coconut source)
        return _coconut_tail_call_of((choice2))(self, asReadP(other))  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __many__(self) -> ReadP:  #57 (line in Coconut source)
        return _coconut_tail_call_of(many)(self)  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __some__(self) -> ReadP:  #59 (line in Coconut source)
        return _coconut_tail_call_of(many1)(self)  #59 (line in Coconut source)


    def __repr__(self) -> str:  #61 (line in Coconut source)
        return "<ReadP>"  #61 (line in Coconut source)


#: pfail :: ReadP a
#: -- always fails

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #61 (line in Coconut source)

pfail: ReadP = ReadP(lambda s, i: [])  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def asReadP(p: T.Any) -> ReadP:  #69 (line in Coconut source)
        """
    asReadP :: ReadP a -> ReadP a
    -- resolves placeholders like pure(x) and empty to ReadP
    """  #69 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_mark_as_match  #73 (line in Coconut source)
    def asReadP(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """
    asReadP :: ReadP a -> ReadP a
    -- resolves placeholders like pure(x) and empty to ReadP
    """  #69 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #69 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #69 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #69 (line in Coconut source)
        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #69 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                p = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #75 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, ReadP):  #75 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_0  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #75 (line in Coconut source)
                    p = _coconut_match_set_name_p  #75 (line in Coconut source)

            if _coconut_match_check_0:  #75 (line in Coconut source)

                    return p  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                p = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #76 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, Polymorphic):  #76 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_1  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #76 (line in Coconut source)
                    p = _coconut_match_set_name_p  #76 (line in Coconut source)

            if _coconut_match_check_0:  #76 (line in Coconut source)

                    return _coconut_tail_call_of(T.cast)(ReadP, (asTypeOf)(p, pfail))  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                p = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #77 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #77 (line in Coconut source)
                    p = _coconut_match_set_name_p  #77 (line in Coconut source)

            if _coconut_match_check_0:  #77 (line in Coconut source)

                    raise TypeError("expected a ReadP parser, got {_coconut_format_0!r}".format(_coconut_format_0=(p)))  #78 (line in Coconut source)



        if _coconut_match_check_0 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asReadP:', _coconut_match_args)  #69 (line in Coconut source)




def readP_to_S(p: T.Any, s: str) -> T.List[(_coconut.typing.Tuple[T.Any, str])]:  #81 (line in Coconut source)
    """
    readP_to_S :: ReadP a -> ReadS a
    -- all parses of s, with the unconsumed input; parses that consume
    --  less come first, as in Haskell
    """  #86 (line in Coconut source)
    return [(a, s[j:]) for a, j in sorted(asReadP(p).run(s, 0), key=_coconut.operator.itemgetter((1)))]  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readP_to_S)  #81 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def readS_to_P(func: _coconut.typing.Callable[[str], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, str])]]) -> ReadP:  #90 (line in Coconut source)
    """
    readS_to_P :: ReadS a -> ReadP a
    -- converts a ReadS parser (like reads) into a ReadP
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: [(a, len(s) - len(rest)) for a, rest in func(s[i:])])  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readS_to_P)  #90 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def readP_to_Maybe(p: ReadP[_coconut_typevar_A_1], s: str) -> Maybe[_coconut_typevar_A_1]:  #98 (line in Coconut source)
    """
    readP_to_Maybe :: ReadP a -> String -> Maybe a
    -- the unique complete parse of s, if there is exactly one (like
    --  Text.Read.readMaybe; not in Haskell's ReadP)
    """  #103 (line in Coconut source)
    from prelude.base.types import Just  #104 (line in Coconut source)
    from prelude.base.types import nothing  #104 (line in Coconut source)
    complete = [a for a, j in asReadP(p).run(s, 0) if j == len(s)]  #105 (line in Coconut source)
    if len(complete) == 1:  #106 (line in Coconut source)
        return _coconut_tail_call_of(Just)(complete[0])  #106 (line in Coconut source)
    return nothing  #106 (line in Coconut source)


# Primitive parsers:

#: get :: ReadP Char
#: -- consumes and returns the next character; fails at the end of input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(readP_to_Maybe)  #98 (line in Coconut source)


get: ReadP[str] = ReadP(lambda s, i: [(s[i], i + 1),] if i < len(s) else [])  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)

#: look :: ReadP String
#: -- returns the rest of the input without consuming it
look: ReadP[str] = ReadP(lambda s, i: [(s[i:], i),])  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)

#: eof :: ReadP ()
#: -- succeeds only at the end of the input
eof: ReadP[Unit] = ReadP(lambda s, i: [((), i),] if i >= len(s) else [])  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def choice2(p: ReadP, q: ReadP) -> ReadP:  #124 (line in Coconut source)
    """
    (+++) :: ReadP a -> ReadP a -> ReadP a
    -- symmetric choice: all the parses of both p and q
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: p.run(s, i) + q.run(s, i))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice2)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def leftChoice(p: ReadP, q: ReadP) -> ReadP:  #132 (line in Coconut source)
    """
    (<++) :: ReadP a -> ReadP a -> ReadP a
    -- left-biased choice: q's parses only if p has none
    """  #136 (line in Coconut source)

    @_coconut_tco  #138 (line in Coconut source)
    def run(s: str, i: int) -> Results:  #138 (line in Coconut source)
        results = p.run(s, i)  #139 (line in Coconut source)
        if results:  #140 (line in Coconut source)
            return results  #140 (line in Coconut source)
        return _coconut_tail_call_of(q.run)(s, i)  #140 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"str": lambda: str, "int": lambda: int, "Results": lambda: Results})  #138 (line in Coconut source)


    return _coconut_tail_call_of(ReadP)(run)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftChoice)  #132 (line in Coconut source)


_coconut_op_U2b_U2b_U2b = choice2  #147 (line in Coconut source)
_coconut_op_U3c_U2b_U2b = leftChoice  #148 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def gather(p: ReadP[_coconut_typevar_A_2]) -> ReadP[(_coconut.typing.Tuple[str, _coconut_typevar_A_2])]:  #151 (line in Coconut source)
    """
    gather :: ReadP a -> ReadP (String, a)
    -- also returns the input that p consumed
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: [((s[i:j], a), j) for a, j in p.run(s, i)])  #156 (line in Coconut source)


# Character and string parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gather)  #151 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> ReadP[str]:  #162 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> ReadP Char
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: [(s[i], i + 1),] if i < len(s) and pred(s[i]) else [])  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def char(c: str) -> ReadP[str]:  #169 (line in Coconut source)
    """
    char :: Char -> ReadP Char
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)((_coconut_complex_partial(_coconut.operator.eq, {1: c}, 2, ())))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def string(target: str) -> ReadP[str]:  #176 (line in Coconut source)
    """
    string :: String -> ReadP String
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: [(target, i + len(target)),] if s.startswith(target, i) else [])  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #176 (line in Coconut source)


def _munch_end(pred: _coconut.typing.Callable[[str], bool], s: str, i: int) -> int:  #183 (line in Coconut source)
    j = next((k for k in range(i, len(s)) if not pred(s[k])), len(s))  #184 (line in Coconut source)
    return j  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_munch_end)  #183 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def munch(pred: _coconut.typing.Callable[[str], bool]) -> ReadP[str]:  #188 (line in Coconut source)
    """
    munch :: (Char -> Bool) -> ReadP String
    -- greedily consumes zero or more characters satisfying pred (with only
    --  one result: the longest)
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: (lambda j: [(s[i:j], j),])(_munch_end(pred, s, i)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(munch)  #188 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def munch1(pred: _coconut.typing.Callable[[str], bool]) -> ReadP[str]:  #197 (line in Coconut source)
    """
    munch1 :: (Char -> Bool) -> ReadP String
    -- greedily consumes one or more characters satisfying pred
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: (lambda j: [(s[i:j], j),] if j > i else [])(_munch_end(pred, s, i)))  #202 (line in Coconut source)


#: skipSpaces :: ReadP ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(munch1)  #197 (line in Coconut source)


skipSpaces: ReadP[Unit] = (munch(str.isspace)).__fmap__(lambda _: ())  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)


# Combinators:


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def choice(ps: _coconut.typing.Iterable[ReadP[_coconut_typevar_A_3]]) -> ReadP[_coconut_typevar_A_3]:  #212 (line in Coconut source)
    """
    choice :: [ReadP a] -> ReadP a
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(((lambda qs: ReadP(lambda s, i: [r for q in qs for r in q.run(s, i)]))))((tuple)(ps))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #212 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def _repeat(p: ReadP, s: str, i: int, at_least: int, at_most: _coconut.typing.Union[int, None]) -> Results:  #223 (line in Coconut source)
    """All the parses of p repeated between at_least and at_most times,
    breadth-first (so without deep recursion)."""  #225 (line in Coconut source)

    @_coconut_tco  #227 (line in Coconut source)
    def step(frontier: T.List[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], int])], n: int, found: Results) -> Results:  #227 (line in Coconut source)
        while True:  #227 (line in Coconut source)
            new_found = found + [(list(xs), j) for xs, j in frontier] if n >= at_least else found  #228 (line in Coconut source)
            if not frontier or (at_most is not None and n >= at_most):  #229 (line in Coconut source)
                return new_found  #230 (line in Coconut source)
            next_frontier = [(xs + (a,), k) for xs, j in frontier for a, k in p.run(s, j) if k > j]  #231 (line in Coconut source)
            try:  #238 (line in Coconut source)
                _coconut_tre_check_0 = step is _coconut_recursive_func_0  #238 (line in Coconut source)
            except _coconut.NameError:  #238 (line in Coconut source)
                _coconut_tre_check_0 = False  #238 (line in Coconut source)
            if _coconut_tre_check_0:  #238 (line in Coconut source)
                (frontier, n, found,) = (next_frontier, n + 1, new_found,)  #238 (line in Coconut source)
                continue  #238 (line in Coconut source)
            else:  #238 (line in Coconut source)
                return _coconut_tail_call_of(step)(next_frontier, n + 1, new_found)  #238 (line in Coconut source)
            return None  #227 (line in Coconut source)

    _coconut_recursive_func_0 = step  #227 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Results": lambda: Results})  #227 (line in Coconut source)


    return _coconut_tail_call_of(step)([((), i),], 0, [])  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeat)  #223 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def count(n: int, p: ReadP[_coconut_typevar_A_4]) -> ReadP[T.List[_coconut_typevar_A_4]]:  #243 (line in Coconut source)
    """
    count :: Int -> ReadP a -> ReadP [a]
    -- exactly n repetitions of p
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: _repeat(p, s, i, n, n))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #243 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #251 (line in Coconut source)
def many(p: ReadP[_coconut_typevar_A_5]) -> ReadP[T.List[_coconut_typevar_A_5]]:  #251 (line in Coconut source)
    """
    many :: ReadP a -> ReadP [a]
    -- zero or more repetitions of p (all of the possible parses)
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: _repeat(p, s, i, 0, None))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #251 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def many1(p: ReadP[_coconut_typevar_A_6]) -> ReadP[T.List[_coconut_typevar_A_6]]:  #259 (line in Coconut source)
    """
    many1 :: ReadP a -> ReadP [a]
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: _repeat(p, s, i, 1, None))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #259 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def skipMany(p: ReadP[T.Any]) -> ReadP[Unit]:  #266 (line in Coconut source)
    """
    skipMany :: ReadP a -> ReadP ()
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(lambda _: ())  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #266 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def skipMany1(p: ReadP[T.Any]) -> ReadP[Unit]:  #273 (line in Coconut source)
    """
    skipMany1 :: ReadP a -> ReadP ()
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(many1(p).__fmap__)(lambda _: ())  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #273 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def between(opening: ReadP[T.Any], closing: ReadP[T.Any], p: ReadP[_coconut_typevar_A_7]) -> ReadP[_coconut_typevar_A_7]:  #280 (line in Coconut source)
    """
    between :: ReadP open -> ReadP close -> ReadP a -> ReadP a
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(opening.__bind__)(lambda _: p.__bind__(lambda x: closing.__fmap__(lambda _: x)))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #280 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def option(default: _coconut_typevar_A_8, p: ReadP[_coconut_typevar_A_8]) -> ReadP[_coconut_typevar_A_8]:  #287 (line in Coconut source)
    """
    option :: a -> ReadP a -> ReadP a
    -- p, or default without consuming any input
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(p, ReadP.__pure__(default))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #287 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def optional(p: ReadP[T.Any]) -> ReadP[Unit]:  #295 (line in Coconut source)
    """
    optional :: ReadP a -> ReadP ()
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(p.__fmap__(lambda _: ()), ReadP.__pure__(()))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #295 (line in Coconut source)


def _cons(x: T.Any, xs: T.List[T.Any]) -> T.List[T.Any]:  #302 (line in Coconut source)
    return [x,] + xs  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons)  #302 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #305 (line in Coconut source)

@_coconut_tco  #305 (line in Coconut source)
def sepBy1(p: ReadP[_coconut_typevar_A_9], sep: ReadP[T.Any]) -> ReadP[T.List[_coconut_typevar_A_9]]:  #305 (line in Coconut source)
    """
    sepBy1 :: ReadP a -> ReadP sep -> ReadP [a]
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: many(sep.__bind__(lambda _: p)).__fmap__(_coconut_partial(_cons, x)))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #305 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #312 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def sepBy(p: ReadP[_coconut_typevar_A_10], sep: ReadP[T.Any]) -> ReadP[T.List[_coconut_typevar_A_10]]:  #312 (line in Coconut source)
    """
    sepBy :: ReadP a -> ReadP sep -> ReadP [a]
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(sepBy1(p, sep), ReadP.__pure__([]))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #312 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def endBy1(p: ReadP[_coconut_typevar_A_11], sep: ReadP[T.Any]) -> ReadP[T.List[_coconut_typevar_A_11]]:  #319 (line in Coconut source)
    """
    endBy1 :: ReadP a -> ReadP sep -> ReadP [a]
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(many1)(p.__bind__(lambda x: sep.__fmap__(lambda _: x)))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #319 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def endBy(p: ReadP[_coconut_typevar_A_12], sep: ReadP[T.Any]) -> ReadP[T.List[_coconut_typevar_A_12]]:  #326 (line in Coconut source)
    """
    endBy :: ReadP a -> ReadP sep -> ReadP [a]
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(many)(p.__bind__(lambda x: sep.__fmap__(lambda _: x)))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #326 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def manyTill(p: ReadP[_coconut_typevar_A_13], end: ReadP[T.Any]) -> ReadP[T.List[_coconut_typevar_A_13]]:  #333 (line in Coconut source)
    """
    manyTill :: ReadP a -> ReadP end -> ReadP [a]
    -- repetitions of p until end succeeds (end's result is discarded)
    """  #337 (line in Coconut source)

    @_coconut_tco  #339 (line in Coconut source)
    def run(s: str, i: int) -> Results:  #339 (line in Coconut source)
        @_coconut_tco  #340 (line in Coconut source)
        def step(frontier: T.List[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], int])], found: Results) -> Results:  #340 (line in Coconut source)
            while True:  #340 (line in Coconut source)
                if not frontier:  #341 (line in Coconut source)
                    return found  #342 (line in Coconut source)
                new_found = found + [(list(xs), k) for xs, j in frontier for _, k in end.run(s, j)]  #343 (line in Coconut source)
                next_frontier = [(xs + (a,), k) for xs, j in frontier for a, k in p.run(s, j) if k > j]  #344 (line in Coconut source)
                try:  #345 (line in Coconut source)
                    _coconut_tre_check_0 = step is _coconut_recursive_func_1  #345 (line in Coconut source)
                except _coconut.NameError:  #345 (line in Coconut source)
                    _coconut_tre_check_0 = False  #345 (line in Coconut source)
                if _coconut_tre_check_0:  #345 (line in Coconut source)
                    (frontier, found,) = (next_frontier, new_found,)  #345 (line in Coconut source)
                    continue  #345 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    return _coconut_tail_call_of(step)(next_frontier, new_found)  #345 (line in Coconut source)
                return None  #340 (line in Coconut source)

        _coconut_recursive_func_1 = step  #340 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Results": lambda: Results})  #340 (line in Coconut source)


        return _coconut_tail_call_of(step)([((), i),], [])  #347 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, {"str": lambda: str, "int": lambda: int, "Results": lambda: Results})  #339 (line in Coconut source)


    return _coconut_tail_call_of(ReadP)(run)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #333 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #352 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def chainl1(p: ReadP[_coconut_typevar_A_14], op: ReadP[_coconut.typing.Callable[[_coconut_typevar_A_14, _coconut_typevar_A_14], _coconut_typevar_A_14]]) -> ReadP[_coconut_typevar_A_14]:  #352 (line in Coconut source)
    """
    chainl1 :: ReadP a -> ReadP (a -> a -> a) -> ReadP a
    -- one or more p separated by op, combined left-associatively
    """  #356 (line in Coconut source)
    rest = many(op.__bind__(lambda f: p.__fmap__(lambda y: (f, y))))  #357 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: rest.__fmap__(lambda pairs: reduce(lambda acc, fy: fy[0](acc, fy[1]), pairs, x)))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl1)  #352 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def chainr1(p: ReadP[_coconut_typevar_A_15], op: ReadP[_coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_A_15], _coconut_typevar_A_15]]) -> ReadP[_coconut_typevar_A_15]:  #361 (line in Coconut source)
    """
    chainr1 :: ReadP a -> ReadP (a -> a -> a) -> ReadP a
    -- one or more p separated by op, combined right-associatively
    """  #365 (line in Coconut source)
    rest = many(op.__bind__(lambda f: p.__fmap__(lambda y: (f, y))))  #366 (line in Coconut source)

    def combine(x: T.Any, pairs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #368 (line in Coconut source)
        if not pairs:  #369 (line in Coconut source)
            return x  #370 (line in Coconut source)
        values = [x,] + [y for _, y in pairs]  #371 (line in Coconut source)
        funcs = [f for f, _ in pairs]  #372 (line in Coconut source)
        return reduce(lambda acc, fx: fx[0](fx[1], acc), zip(reversed(funcs), reversed(values[:-1])), values[-1])  #373 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine, None, {"T": lambda: T, "_coconut": lambda: _coconut})  #368 (line in Coconut source)


    return _coconut_tail_call_of(p.__bind__)(lambda x: rest.__fmap__(_coconut_partial(combine, x)))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr1)  #361 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #382 (line in Coconut source)
def chainl(p: ReadP[_coconut_typevar_A_16], op: ReadP[_coconut.typing.Callable[[_coconut_typevar_A_16, _coconut_typevar_A_16], _coconut_typevar_A_16]], default: _coconut_typevar_A_16) -> ReadP[_coconut_typevar_A_16]:  #382 (line in Coconut source)
    """
    chainl :: ReadP a -> ReadP (a -> a -> a) -> a -> ReadP a
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(chainl1(p, op), ReadP.__pure__(default))  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl)  #382 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #389 (line in Coconut source)
def chainr(p: ReadP[_coconut_typevar_A_17], op: ReadP[_coconut.typing.Callable[[_coconut_typevar_A_17, _coconut_typevar_A_17], _coconut_typevar_A_17]], default: _coconut_typevar_A_17) -> ReadP[_coconut_typevar_A_17]:  #389 (line in Coconut source)
    """
    chainr :: ReadP a -> ReadP (a -> a -> a) -> a -> ReadP a
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(chainr1(p, op), ReadP.__pure__(default))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr)  #389 (line in Coconut source)


__all__ = ["ReadP", "asReadP", "pfail", "readP_to_S", "readS_to_P", "readP_to_Maybe", "get", "look", "eof", "choice2", "leftChoice", "_coconut_op_U2b_U2b_U2b", "_coconut_op_U3c_U2b_U2b", "gather", "satisfy", "char", "string", "munch", "munch1", "skipSpaces", "choice", "count", "many", "many1", "skipMany", "skipMany1", "between", "option", "optional", "sepBy", "sepBy1", "endBy", "endBy1", "manyTill", "chainl", "chainr", "chainl1", "chainr1"]  #396 (line in Coconut source)
