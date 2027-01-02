#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xec178e10

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/ParserCombinators/ReadP.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.ParserCombinators.ReadP: a parallel ("list of successes") parser
combinator library.

ReadP is a Functor, Applicative, Monad, MonadFail, and Alternative
(where (<|>) is symmetric choice, like (+++)), so it works with
do notation and all the generic combinators. Parse with readP_to_S:

    from prelude.Text.ParserCombinators.ReadP import *
    from prelude import operator <$>, operator <*
    number = (int <$> munch1(str.isdigit))
    readP_to_S(sepBy(number, char(",")) <* eof, "1,22,333")  # [([1, 22, 333], "")]

(+++) and (<++) are available as custom operators. Note that (+++)
shares its name with Control.Arrow's; import whichever you need.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.classes import Monadic  #21 (line in Coconut source)
from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.base.classes import Polymorphic  #21 (line in Coconut source)


#: the state a parser runs on: the whole input and the current position
if TYPE_CHECKING:  #25 (line in Coconut source)
    Input = _coconut.TypeAliasType("Input", '(_coconut.typing.Tuple[str, int])')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Input = _coconut_type_alias('Input', '(_coconut.typing.Tuple[str, int])', _coconut.globals())  #25 (line in Coconut source)


#: the results of running a parser: each result and the position after it
if TYPE_CHECKING:  #28 (line in Coconut source)
    Results = _coconut.TypeAliasType("Results", 'T.List[(_coconut.typing.Tuple[T.Any, int])]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Results = _coconut_type_alias('Results', 'T.List[(_coconut.typing.Tuple[T.Any, int])]', _coconut.globals())  #28 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #57 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_ReadP(_coconut.typing.Tuple['_coconut.typing.Callable[[str, int], Results]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('run',)  #31 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[str, int], Results]') -> 'ReadP[_coconut.typing.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[str, int], Results]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_ReadP(_coconut.NamedTuple("ReadP", [("run", '_coconut.typing.Callable[[str, int], Results]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        run: _coconut.typing.Callable[[str, int], Results]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #31 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #31 (line in Coconut source)
        __iter_getitem__ = None  #31 (line in Coconut source)

    @staticmethod  #37 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ReadP[_coconut_typevar_B_0]:  #38 (line in Coconut source)
        return ReadP(lambda s, i: [(x, i),])  #38 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ReadP[_coconut_typevar_B_1]:  #40 (line in Coconut source)
        return ReadP(lambda s, i: [(func(a), j) for a, j in self.run(s, i)])  #41 (line in Coconut source)


    def __ap__(self, other: T.Any) -> ReadP:  #43 (line in Coconut source)
        return T.cast(ReadP[T.Any], self).__bind__(lambda f: asReadP(other).__fmap__(f))  #44 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ReadP[_coconut_typevar_B_2]]) -> ReadP[_coconut_typevar_B_2]:  #46 (line in Coconut source)
        return ReadP(  #47 (line in Coconut source)
            lambda s, i: [r for a, j in self.run(s, i) for r in asReadP(func(a)).run(s, j)])  #48 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __fail__(msg: str) -> ReadP:  #52 (line in Coconut source)
        return pfail  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __empty__() -> ReadP:  #55 (line in Coconut source)
        return pfail  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __alt__(self, other: ReadP[_coconut_typevar_B_3]) -> ReadP[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #57 (line in Coconut source)
        return _coconut_tail_call_of((choice2))(self, asReadP(other))  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __many__(self) -> ReadP:  #59 (line in Coconut source)
        return _coconut_tail_call_of(many)(self)  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __some__(self) -> ReadP:  #61 (line in Coconut source)
        return _coconut_tail_call_of(many1)(self)  #61 (line in Coconut source)


    def __repr__(self) -> str:  #63 (line in Coconut source)
        return "<ReadP>"  #63 (line in Coconut source)


    #: pfail :: ReadP a
    #: -- always fails

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #63 (line in Coconut source)

pfail: ReadP = ReadP(lambda s, i: [])  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #71 (line in Coconut source)

def lazy(thunk: _coconut.typing.Callable[[], ReadP[_coconut_typevar_A_1]]) -> ReadP[_coconut_typevar_A_1]:  #71 (line in Coconut source)
    """
    lazy :: (() -> ReadP a) -> ReadP a
    -- the parser that thunk() returns, built only when it runs, for grammars
    --  that refer to themselves
    """  #76 (line in Coconut source)
    return ReadP(lambda s, i: asReadP(thunk()).run(s, i))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #71 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    def asReadP(p: T.Any) -> ReadP:  #80 (line in Coconut source)
        """
    asReadP :: ReadP a -> ReadP a
    -- resolves placeholders like pure(x) and empty to ReadP
    """  #80 (line in Coconut source)

        if _coconut.isinstance(p, ReadP):  #86 (line in Coconut source)
            _coconut_case_p_0 = p  #86 (line in Coconut source)
            return _coconut_case_p_0  #86 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #87 (line in Coconut source)
        if _coconut.is_instance(p, _coconut_case_instance_0):  #87 (line in Coconut source)
            _coconut_case_p_1 = p  #87 (line in Coconut source)
            return T.cast(ReadP, (asTypeOf)(_coconut_case_p_1, pfail))  #87 (line in Coconut source)
        raise TypeError(f"expected a ReadP parser, got {p!r}")  #89 (line in Coconut source)


else:  #80 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'ReadP'})  #80 (line in Coconut source)
    def asReadP(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """
    asReadP :: ReadP a -> ReadP a
    -- resolves placeholders like pure(x) and empty to ReadP
    """  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #86 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, ReadP):  #86 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_0  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                p = _coconut_match_set_name_p  #86 (line in Coconut source)

                return p  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #87 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, Polymorphic):  #87 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_1  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                p = _coconut_match_set_name_p  #87 (line in Coconut source)

                return T.cast(ReadP, (asTypeOf)(p, pfail))  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #88 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                p = _coconut_match_set_name_p  #88 (line in Coconut source)

                raise TypeError(f"expected a ReadP parser, got {p!r}")  #89 (line in Coconut source)



        if _coconut_match_check_0 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asReadP', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




def readP_to_S(p: T.Any, s: str) -> T.List[(_coconut.typing.Tuple[T.Any, str])]:  #92 (line in Coconut source)
    """
    readP_to_S :: ReadP a -> ReadS a
    -- all parses of s, with the unconsumed input; parses that consume
    --  less come first, as in Haskell
    """  #97 (line in Coconut source)
    return [(a, s[j:]) for a, j in sorted(asReadP(p).run(s, 0), key=_coconut.operator.itemgetter((1)))]  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readP_to_S)  #92 (line in Coconut source)


def readS_to_P(func: _coconut.typing.Callable[[str], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, str])]]) -> ReadP:  #101 (line in Coconut source)
    """
    readS_to_P :: ReadS a -> ReadP a
    -- converts a ReadS parser (like reads) into a ReadP
    """  #105 (line in Coconut source)
    return ReadP(lambda s, i: [(a, len(s) - len(rest)) for a, rest in func(s[i:])])  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readS_to_P)  #101 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def readP_to_Maybe(p: ReadP[_coconut_typevar_A_2], s: str) -> Maybe[_coconut_typevar_A_2]:  #109 (line in Coconut source)
    """
    readP_to_Maybe :: ReadP a -> String -> Maybe a
    -- the unique complete parse of s, if there is exactly one (like
    --  Text.Read.readMaybe; not in Haskell's ReadP)
    """  #114 (line in Coconut source)
    from prelude.base.types import Just  #115 (line in Coconut source)
    from prelude.base.types import nothing  #115 (line in Coconut source)
    complete = [a for a, j in asReadP(p).run(s, 0) if j == len(s)]  #116 (line in Coconut source)
    if len(complete) == 1:  #117 (line in Coconut source)
        return _coconut_tail_call_of(Just)(complete[0])  #117 (line in Coconut source)
    return nothing  #117 (line in Coconut source)


# Primitive parsers:

#: get :: ReadP Char
#: -- consumes and returns the next character; fails at the end of input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(readP_to_Maybe)  #109 (line in Coconut source)


get: ReadP[str] = ReadP(lambda s, i: [(s[i], i + 1),] if i < len(s) else [])  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)

#: look :: ReadP String
#: -- returns the rest of the input without consuming it
look: ReadP[str] = ReadP(lambda s, i: [(s[i:], i),])  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)

#: eof :: ReadP ()
#: -- succeeds only at the end of the input
eof: ReadP[Unit] = ReadP(lambda s, i: [((), i),] if i >= len(s) else [])  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


def choice2(p: ReadP, q: ReadP) -> ReadP:  #135 (line in Coconut source)
    """
    (+++) :: ReadP a -> ReadP a -> ReadP a
    -- symmetric choice: all the parses of both p and q
    """  #139 (line in Coconut source)
    return ReadP(lambda s, i: p.run(s, i) + q.run(s, i))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice2)  #135 (line in Coconut source)


def leftChoice(p: ReadP, q: ReadP) -> ReadP:  #143 (line in Coconut source)
    """
    (<++) :: ReadP a -> ReadP a -> ReadP a
    -- left-biased choice: q's parses only if p has none
    """  #147 (line in Coconut source)

    @_coconut_tco  #149 (line in Coconut source)
    def run(s: str, i: int) -> Results:  #149 (line in Coconut source)
        results = p.run(s, i)  #150 (line in Coconut source)
        if results:  #151 (line in Coconut source)
            return results  #151 (line in Coconut source)
        return _coconut_tail_call_of(q.run)(s, i)  #151 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"str": lambda: str, "int": lambda: int, "Results": lambda: Results})  #149 (line in Coconut source)


    return ReadP(run)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftChoice)  #143 (line in Coconut source)


_coconut_op_U2b_U2b_U2b = choice2  #158 (line in Coconut source)
_coconut_op_U3c_U2b_U2b = leftChoice  #159 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #162 (line in Coconut source)

def gather(p: ReadP[_coconut_typevar_A_3]) -> ReadP[(_coconut.typing.Tuple[str, _coconut_typevar_A_3])]:  #162 (line in Coconut source)
    """
    gather :: ReadP a -> ReadP (String, a)
    -- also returns the input that p consumed
    """  #166 (line in Coconut source)
    return ReadP(lambda s, i: [((s[i:j], a), j) for a, j in p.run(s, i)])  #167 (line in Coconut source)


# Character and string parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gather)  #162 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> ReadP[str]:  #173 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> ReadP Char
    """  #176 (line in Coconut source)
    return ReadP(lambda s, i: [(s[i], i + 1),] if i < len(s) and pred(s[i]) else [])  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def char(c: str) -> ReadP[str]:  #180 (line in Coconut source)
    """
    char :: Char -> ReadP Char
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)((_coconut_complex_partial(_coconut.operator.eq, {1: c}, 2, ())))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #180 (line in Coconut source)


def string(target: str) -> ReadP[str]:  #187 (line in Coconut source)
    """
    string :: String -> ReadP String
    """  #190 (line in Coconut source)
    return ReadP(lambda s, i: [(target, i + len(target)),] if s.startswith(target, i) else [])  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #187 (line in Coconut source)


def _munch_end(pred: _coconut.typing.Callable[[str], bool], s: str, i: int) -> int:  #194 (line in Coconut source)
    j = next((k for k in range(i, len(s)) if not pred(s[k])), len(s))  #195 (line in Coconut source)
    return j  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_munch_end)  #194 (line in Coconut source)


def munch(pred: _coconut.typing.Callable[[str], bool]) -> ReadP[str]:  #199 (line in Coconut source)
    """
    munch :: (Char -> Bool) -> ReadP String
    -- greedily consumes zero or more characters satisfying pred (with only
    --  one result: the longest)
    """  #204 (line in Coconut source)
    return ReadP(lambda s, i: (lambda j: [(s[i:j], j),])(_munch_end(pred, s, i)))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(munch)  #199 (line in Coconut source)


def munch1(pred: _coconut.typing.Callable[[str], bool]) -> ReadP[str]:  #208 (line in Coconut source)
    """
    munch1 :: (Char -> Bool) -> ReadP String
    -- greedily consumes one or more characters satisfying pred
    """  #212 (line in Coconut source)
    return ReadP(lambda s, i: (lambda j: [(s[i:j], j),] if j > i else [])(_munch_end(pred, s, i)))  #213 (line in Coconut source)


#: skipSpaces :: ReadP ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(munch1)  #208 (line in Coconut source)


skipSpaces: ReadP[Unit] = (munch(str.isspace)).__fmap__(lambda _: ())  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)


# Combinators:


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def choice(ps: _coconut.typing.Iterable[ReadP[_coconut_typevar_A_4]]) -> ReadP[_coconut_typevar_A_4]:  #223 (line in Coconut source)
    """
    choice :: [ReadP a] -> ReadP a
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(((lambda qs: ReadP(lambda s, i: [r for q in qs for r in q.run(s, i)]))))(  #227 (line in Coconut source)
        (tuple)(ps))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #223 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _repeat(p: ReadP, s: str, i: int, at_least: int, at_most: _coconut.typing.Union[int, None]) -> Results:  #234 (line in Coconut source)
    """All the parses of p repeated between at_least and at_most times,
    breadth-first (so without deep recursion)."""  #236 (line in Coconut source)

    @_coconut_tco  #238 (line in Coconut source)
    def step(  #238 (line in Coconut source)
        frontier: T.List[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], int])],  #239 (line in Coconut source)
        n: int,  #240 (line in Coconut source)
        found: Results  #241 (line in Coconut source)
        ) -> Results:  #242 (line in Coconut source)
        while True:  #238 (line in Coconut source)
            new_found = (  #243 (line in Coconut source)
                found + [(list(xs), j) for xs, j in frontier] if n >= at_least else found)  #244 (line in Coconut source)
            if not frontier or (at_most is not None and n >= at_most):  #246 (line in Coconut source)
                return new_found  #247 (line in Coconut source)
            next_frontier = [  #248 (line in Coconut source)
                (xs + (a,), k)  #249 (line in Coconut source)
                for xs, j in frontier  #250 (line in Coconut source)
                for a, k in p.run(s, j)  #251 (line in Coconut source)
                # stop repeating parsers that succeed without consuming input
                if k > j]  #253 (line in Coconut source)
            try:  #255 (line in Coconut source)
                _coconut_tre_check_0 = step is _coconut_recursive_func_0  #255 (line in Coconut source)
            except _coconut.NameError:  #255 (line in Coconut source)
                _coconut_tre_check_0 = False  #255 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #255 (line in Coconut source)
                (frontier, n, found,) = (next_frontier, n + 1, new_found,)  #255 (line in Coconut source)
                continue  #255 (line in Coconut source)
            else:  #255 (line in Coconut source)
                return _coconut_tail_call_of(step)(next_frontier, n + 1, new_found)  #255 (line in Coconut source)
            return None  #238 (line in Coconut source)

    _coconut_recursive_func_0 = step  #238 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None,  #238 (line in Coconut source)
        lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Results": lambda: Results})  #239 (line in Coconut source)


    return _coconut_tail_call_of(step)([((), i),], 0, [])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeat)  #234 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #260 (line in Coconut source)

def count(n: int, p: ReadP[_coconut_typevar_A_5]) -> ReadP[T.List[_coconut_typevar_A_5]]:  #260 (line in Coconut source)
    """
    count :: Int -> ReadP a -> ReadP [a]
    -- exactly n repetitions of p
    """  #264 (line in Coconut source)
    return ReadP(lambda s, i: _repeat(p, s, i, n, n))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #260 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #268 (line in Coconut source)

def many(p: ReadP[_coconut_typevar_A_6]) -> ReadP[T.List[_coconut_typevar_A_6]]:  #268 (line in Coconut source)
    """
    many :: ReadP a -> ReadP [a]
    -- zero or more repetitions of p (all of the possible parses)
    """  #272 (line in Coconut source)
    return ReadP(lambda s, i: _repeat(p, s, i, 0, None))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #268 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #276 (line in Coconut source)

def many1(p: ReadP[_coconut_typevar_A_7]) -> ReadP[T.List[_coconut_typevar_A_7]]:  #276 (line in Coconut source)
    """
    many1 :: ReadP a -> ReadP [a]
    """  #279 (line in Coconut source)
    return ReadP(lambda s, i: _repeat(p, s, i, 1, None))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def skipMany(p: ReadP[T.Any]) -> ReadP[Unit]:  #283 (line in Coconut source)
    """
    skipMany :: ReadP a -> ReadP ()
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(many(p).__fmap__)(lambda _: ())  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #283 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def skipMany1(p: ReadP[T.Any]) -> ReadP[Unit]:  #290 (line in Coconut source)
    """
    skipMany1 :: ReadP a -> ReadP ()
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(many1(p).__fmap__)(lambda _: ())  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #290 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def between(opening: ReadP[T.Any], closing: ReadP[T.Any], p: ReadP[_coconut_typevar_A_8]) -> ReadP[_coconut_typevar_A_8]:  #297 (line in Coconut source)
    """
    between :: ReadP open -> ReadP close -> ReadP a -> ReadP a
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(opening.__bind__)(  #301 (line in Coconut source)
        lambda _: p.__bind__(  #302 (line in Coconut source)
            lambda x: closing.__fmap__(lambda _: x)))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #297 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def option(default: _coconut_typevar_A_9, p: ReadP[_coconut_typevar_A_9]) -> ReadP[_coconut_typevar_A_9]:  #308 (line in Coconut source)
    """
    option :: a -> ReadP a -> ReadP a
    -- p, or default without consuming any input
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(p, ReadP.__pure__(default))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #308 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def optional(p: ReadP[T.Any]) -> ReadP[Unit]:  #316 (line in Coconut source)
    """
    optional :: ReadP a -> ReadP ()
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(p.__fmap__(lambda _: ()), ReadP.__pure__(()))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #316 (line in Coconut source)


def _cons(x: T.Any, xs: T.List[T.Any]) -> T.List[T.Any]:  #323 (line in Coconut source)
    return [x,] + xs  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons)  #323 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def sepBy1(p: ReadP[_coconut_typevar_A_10], sep: ReadP[T.Any]) -> ReadP[T.List[_coconut_typevar_A_10]]:  #326 (line in Coconut source)
    """
    sepBy1 :: ReadP a -> ReadP sep -> ReadP [a]
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: many(sep.__bind__(lambda _: p)).__fmap__(_coconut_partial(_cons, x)))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #326 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def sepBy(p: ReadP[_coconut_typevar_A_11], sep: ReadP[T.Any]) -> ReadP[T.List[_coconut_typevar_A_11]]:  #333 (line in Coconut source)
    """
    sepBy :: ReadP a -> ReadP sep -> ReadP [a]
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(sepBy1(p, sep), ReadP.__pure__([]))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #333 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def endBy1(p: ReadP[_coconut_typevar_A_12], sep: ReadP[T.Any]) -> ReadP[T.List[_coconut_typevar_A_12]]:  #340 (line in Coconut source)
    """
    endBy1 :: ReadP a -> ReadP sep -> ReadP [a]
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(many1)(p.__bind__(lambda x: sep.__fmap__(lambda _: x)))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #340 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def endBy(p: ReadP[_coconut_typevar_A_13], sep: ReadP[T.Any]) -> ReadP[T.List[_coconut_typevar_A_13]]:  #347 (line in Coconut source)
    """
    endBy :: ReadP a -> ReadP sep -> ReadP [a]
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(many)(p.__bind__(lambda x: sep.__fmap__(lambda _: x)))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #347 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #354 (line in Coconut source)

def manyTill(p: ReadP[_coconut_typevar_A_14], end: ReadP[T.Any]) -> ReadP[T.List[_coconut_typevar_A_14]]:  #354 (line in Coconut source)
    """
    manyTill :: ReadP a -> ReadP end -> ReadP [a]
    -- repetitions of p until end succeeds (end's result is discarded)
    """  #358 (line in Coconut source)

    @_coconut_tco  #360 (line in Coconut source)
    def run(s: str, i: int) -> Results:  #360 (line in Coconut source)
        @_coconut_tco  #361 (line in Coconut source)
        def step(  #361 (line in Coconut source)
            frontier: T.List[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], int])],  #362 (line in Coconut source)
            found: Results  #363 (line in Coconut source)
            ) -> Results:  #364 (line in Coconut source)
            while True:  #361 (line in Coconut source)
                if not frontier:  #365 (line in Coconut source)
                    return found  #366 (line in Coconut source)
                new_found = found + [  #367 (line in Coconut source)
                    (list(xs), k) for xs, j in frontier for _, k in end.run(s, j)]  #368 (line in Coconut source)
                next_frontier = [  #370 (line in Coconut source)
                    (xs + (a,), k) for xs, j in frontier for a, k in p.run(s, j) if k > j]  #371 (line in Coconut source)
                try:  #373 (line in Coconut source)
                    _coconut_tre_check_0 = step is _coconut_recursive_func_1  #373 (line in Coconut source)
                except _coconut.NameError:  #373 (line in Coconut source)
                    _coconut_tre_check_0 = False  #373 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #373 (line in Coconut source)
                    (frontier, found,) = (next_frontier, new_found,)  #373 (line in Coconut source)
                    continue  #373 (line in Coconut source)
                else:  #373 (line in Coconut source)
                    return _coconut_tail_call_of(step)(next_frontier, new_found)  #373 (line in Coconut source)
                return None  #361 (line in Coconut source)

        _coconut_recursive_func_1 = step  #361 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None,  #361 (line in Coconut source)
            lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "Results": lambda: Results})  #362 (line in Coconut source)


        return _coconut_tail_call_of(step)([((), i),], [])  #375 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"str": lambda: str, "int": lambda: int, "Results": lambda: Results})  #360 (line in Coconut source)


    return ReadP(run)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #354 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #380 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def chainl1(p: ReadP[_coconut_typevar_A_15], op: ReadP[_coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_A_15], _coconut_typevar_A_15]]) -> ReadP[_coconut_typevar_A_15]:  #380 (line in Coconut source)
    """
    chainl1 :: ReadP a -> ReadP (a -> a -> a) -> ReadP a
    -- one or more p separated by op, combined left-associatively
    """  #384 (line in Coconut source)
    rest = many(op.__bind__(lambda f: p.__fmap__(lambda y: (f, y))))  #385 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(  #386 (line in Coconut source)
        lambda x: rest.__fmap__(  #387 (line in Coconut source)
            lambda pairs: reduce(lambda acc, fy: fy[0](acc, fy[1]), pairs, x)))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl1)  #380 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #393 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def chainr1(p: ReadP[_coconut_typevar_A_16], op: ReadP[_coconut.typing.Callable[[_coconut_typevar_A_16, _coconut_typevar_A_16], _coconut_typevar_A_16]]) -> ReadP[_coconut_typevar_A_16]:  #393 (line in Coconut source)
    """
    chainr1 :: ReadP a -> ReadP (a -> a -> a) -> ReadP a
    -- one or more p separated by op, combined right-associatively
    """  #397 (line in Coconut source)
    rest = many(op.__bind__(lambda f: p.__fmap__(lambda y: (f, y))))  #398 (line in Coconut source)

    def combine(x: T.Any, pairs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #400 (line in Coconut source)
        if not pairs:  #401 (line in Coconut source)
            return x  #402 (line in Coconut source)
        values = [x,] + [y for _, y in pairs]  #403 (line in Coconut source)
        funcs = [f for f, _ in pairs]  #404 (line in Coconut source)
        return reduce(  #405 (line in Coconut source)
            lambda acc, fx: fx[0](fx[1], acc),  #406 (line in Coconut source)
            zip(reversed(funcs), reversed(values[:-1])),  #407 (line in Coconut source)
            values[-1])  #408 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #400 (line in Coconut source)


    return _coconut_tail_call_of(p.__bind__)(lambda x: rest.__fmap__(_coconut_partial(combine, x)))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr1)  #393 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def chainl(p: ReadP[_coconut_typevar_A_17], op: ReadP[_coconut.typing.Callable[[_coconut_typevar_A_17, _coconut_typevar_A_17], _coconut_typevar_A_17]], default: _coconut_typevar_A_17) -> ReadP[_coconut_typevar_A_17]:  #414 (line in Coconut source)
    """
    chainl :: ReadP a -> ReadP (a -> a -> a) -> a -> ReadP a
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(chainl1(p, op), ReadP.__pure__(default))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl)  #414 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #421 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def chainr(p: ReadP[_coconut_typevar_A_18], op: ReadP[_coconut.typing.Callable[[_coconut_typevar_A_18, _coconut_typevar_A_18], _coconut_typevar_A_18]], default: _coconut_typevar_A_18) -> ReadP[_coconut_typevar_A_18]:  #421 (line in Coconut source)
    """
    chainr :: ReadP a -> ReadP (a -> a -> a) -> a -> ReadP a
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of((choice2))(chainr1(p, op), ReadP.__pure__(default))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr)  #421 (line in Coconut source)


__all__ = [  #428 (line in Coconut source)
    "ReadP",  #429 (line in Coconut source)
    "asReadP",  #430 (line in Coconut source)
    "pfail",  #431 (line in Coconut source)
    "readP_to_S",  #432 (line in Coconut source)
    "readS_to_P",  #433 (line in Coconut source)
    "readP_to_Maybe",  #434 (line in Coconut source)
    "get",  #435 (line in Coconut source)
    "look",  #436 (line in Coconut source)
    "lazy",  #437 (line in Coconut source)
    "eof",  #438 (line in Coconut source)
    "choice2",  #439 (line in Coconut source)
    "leftChoice", "_coconut_op_U2b_U2b_U2b", "_coconut_op_U3c_U2b_U2b",  #440 (line in Coconut source)
    "gather",  #443 (line in Coconut source)
    "satisfy",  #444 (line in Coconut source)
    "char",  #445 (line in Coconut source)
    "string",  #446 (line in Coconut source)
    "munch",  #447 (line in Coconut source)
    "munch1",  #448 (line in Coconut source)
    "skipSpaces",  #449 (line in Coconut source)
    "choice",  #450 (line in Coconut source)
    "count",  #451 (line in Coconut source)
    "many",  #452 (line in Coconut source)
    "many1",  #453 (line in Coconut source)
    "skipMany",  #454 (line in Coconut source)
    "skipMany1",  #455 (line in Coconut source)
    "between",  #456 (line in Coconut source)
    "option",  #457 (line in Coconut source)
    "optional",  #458 (line in Coconut source)
    "sepBy",  #459 (line in Coconut source)
    "sepBy1",  #460 (line in Coconut source)
    "endBy",  #461 (line in Coconut source)
    "endBy1",  #462 (line in Coconut source)
    "manyTill",  #463 (line in Coconut source)
    "chainl",  #464 (line in Coconut source)
    "chainr",  #465 (line in Coconut source)
    "chainl1",  #466 (line in Coconut source)
    "chainr1"]  #467 (line in Coconut source)
