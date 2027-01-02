#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4c0fe09e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Pipes/Attoparsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Attoparsec (the pipes-attoparsec package): Attoparsec's parsers for
producers of text or bytes, whose pieces can end anywhere.

    result = await runEffect(for_(parsed(row, PB.stdin), insert))

parse turns a parser into a Pipes.Parse parser, for one value, and parsed gives
a producer of all of the values. If something can't be parsed, what's left is
just as it was before the parser tried it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.classes import seqM  #14 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #16 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Done  #17 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Fail  #17 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import IResult  #17 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Partial  #17 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parse as _parse  #17 (line in Coconut source)
from prelude.Data.Attoparsec.Types import Parser as _Parser  #24 (line in Coconut source)
from prelude.Pipes import Producer  #25 (line in Coconut source)
from prelude.Pipes import yield_  #25 (line in Coconut source)
from prelude.Pipes import _Action  #25 (line in Coconut source)
from prelude.Pipes import _Return  #25 (line in Coconut source)
from prelude.Pipes.Parse import Parser  #26 (line in Coconut source)
from prelude.base.chunks import _next_some  #27 (line in Coconut source)
from prelude.base.chunks import _some  #27 (line in Coconut source)


#: class (Eq a, Monoid a) => ParserInput a
if TYPE_CHECKING:  #31 (line in Coconut source)
    ParserInput = _coconut.TypeAliasType("ParserInput", '_coconut.typing.Union[str, bytes]')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    ParserInput = _coconut_type_alias('ParserInput', '_coconut.typing.Union[str, bytes]', _coconut.globals())  #31 (line in Coconut source)



class ParsingError(Exception):  #34 (line in Coconut source)
    """
    data ParsingError = ParsingError {peContexts :: [String], peMessage :: String}
    """  #37 (line in Coconut source)
    peContexts: _coconut.typing.Sequence[str]  #38 (line in Coconut source)
    peMessage: str  #39 (line in Coconut source)
    __match_args__ = ("peContexts", "peMessage")  #40 (line in Coconut source)

    def __init__(self, peContexts: _coconut.typing.Sequence[str], peMessage: str) -> None:  #42 (line in Coconut source)
        super().__init__(peContexts, peMessage)  #43 (line in Coconut source)
        self.peContexts = peContexts  #44 (line in Coconut source)
        self.peMessage = peMessage  #45 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #47 (line in Coconut source)
        return (_coconut.isinstance)(other, ParsingError) and self.args == other.args  #48 (line in Coconut source)


    def __hash__(self) -> int:  #50 (line in Coconut source)
        return hash((tuple(self.peContexts), self.peMessage))  #50 (line in Coconut source)


    #: what's been found with how many elements (if anything), and what's left

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #50 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)

if TYPE_CHECKING:  #54 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '(_coconut.typing.Tuple[Maybe[Either[ParsingError, (_coconut.typing.Tuple[int, T.Any])]], Producer[T.Any, T.Any]])')  # type: _coconut.typing.TypeAlias  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '(_coconut.typing.Tuple[Maybe[Either[ParsingError, (_coconut.typing.Tuple[int, T.Any])]], Producer[T.Any, T.Any]])', _coconut.globals())  #54 (line in Coconut source)



@_coconut_tco  #57 (line in Coconut source)
def _parsed_one(parser: _Parser[T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #57 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_next_some(p), (lambda found: (  #58 (line in Coconut source)
        _go_on([found.x[0],], _parse(parser, found.x[0]), found.x[1])  #59 (line in Coconut source)
        if (isinstance)(found, Right) else pure((nothing, _Return(found.x))))))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed_one)  #57 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def _go_on(read: _coconut.typing.Sequence[T.Any], result: IResult, rest: Producer[T.Any, T.Any]) -> T.Any:  #64 (line in Coconut source)
        """What a parser gives, if it's been given the pieces that are in read."""  #64 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #64 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Fail, 3)[0] or Fail) or _coconut.isinstance(result, _coconut.unhandled_data_type(Done, 2)[0] or Done) or _coconut.isinstance(result, _coconut.unhandled_data_type(Partial, 1)[0] or Partial):  #64 (line in Coconut source)
                pass  #64 (line in Coconut source)
            else:  #64 (line in Coconut source)
                _coconut.match_must_be_total(result)  #64 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Fail, 'Fail', 3)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Done, 'Done', 2)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        if _coconut.isinstance(result, Fail):  #67 (line in Coconut source)
            contexts = _coconut.data_fields_tuple(_coconut.fields_of(Fail)(result))[1]  #67 (line in Coconut source)
            msg = _coconut.data_fields_tuple(_coconut.fields_of(Fail)(result))[2]  #67 (line in Coconut source)
            return pure((  #67 (line in Coconut source)
                Just(Left(ParsingError(contexts, msg))),  #68 (line in Coconut source)
                reduce(lambda acc, xs: (seqM)(yield_(xs), acc), reversed(read), rest)))  #69 (line in Coconut source)
        if _coconut.isinstance(result, Done):  #71 (line in Coconut source)
            left = _coconut.data_fields_tuple(_coconut.fields_of(Done)(result))[0]  #71 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Done)(result))[1]  #71 (line in Coconut source)
            return pure((  #71 (line in Coconut source)
                Just(Right((len(read[0][:0].join(read)) - len(left), x))),  #72 (line in Coconut source)
                (seqM)(_some(left), rest)))  #73 (line in Coconut source)
        if _coconut.isinstance(result, Partial):  #75 (line in Coconut source)
            resume = _coconut.data_fields_tuple(_coconut.fields_of(Partial)(result))[0]  #75 (line in Coconut source)
            return (bind)(_next_some(rest), (lambda found: (  #75 (line in Coconut source)
                _go_on([*read, found.x[0]], resume(found.x[0]), found.x[1])  #76 (line in Coconut source)
                if (isinstance)(found, Right)  #77 (line in Coconut source)
                else _go_on(read, resume(read[0][:0]), _Return(found.x)))))  #78 (line in Coconut source)


        raise _coconut.NotImplementedError  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('2 read, result, rest', {"read": '_coconut.typing.Sequence[T.Any]', "result": 'IResult', "rest": 'Producer[T.Any, T.Any]', "return": 'T.Any'})  #64 (line in Coconut source)
    def _go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """What a parser gives, if it's been given the pieces that are in read."""  #64 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("read" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_set_name_read = _coconut_match_args[0]  #67 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #67 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Fail if TYPE_CHECKING or _coconut_type(Fail) is _coconut_type else _coconut_checkable(Fail)):  #67 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Fail, 'Fail', 3)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1  #67 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_contexts = _coconut_match_temp_2[1]  #67 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_2[2]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #67 (line in Coconut source)
                        _coconut_match_check_0 = None  #67 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Fail, 'Fail', 3, ())  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                read = _coconut_match_set_name_read  #67 (line in Coconut source)
                contexts = _coconut_match_set_name_contexts  #67 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #67 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #67 (line in Coconut source)

                return _coconut_tail_call_of(pure)((  #67 (line in Coconut source)
                    Just(Left(ParsingError(contexts, msg))),  #68 (line in Coconut source)
                    reduce(lambda acc, xs: (seqM)(yield_(xs), acc), reversed(read), rest)))  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("read" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_set_name_read = _coconut_match_args[0]  #71 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #71 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #71 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Done, 'Done', 2)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_4  #71 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_5[0]  #71 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #71 (line in Coconut source)
                        _coconut_match_check_0 = None  #71 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Done, 'Done', 2, ())  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                read = _coconut_match_set_name_read  #71 (line in Coconut source)
                left = _coconut_match_set_name_left  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #71 (line in Coconut source)

                return _coconut_tail_call_of(pure)((  #71 (line in Coconut source)
                    Just(Right((len(read[0][:0].join(read)) - len(left), x))),  #72 (line in Coconut source)
                    (seqM)(_some(left), rest)))  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("read" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_set_name_read = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #75 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Partial if TYPE_CHECKING or _coconut_type(Partial) is _coconut_type else _coconut_checkable(Partial)):  #75 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_7  #75 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_8[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #75 (line in Coconut source)
                        _coconut_match_check_0 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Partial, 'Partial', 1, ())  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                read = _coconut_match_set_name_read  #75 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #75 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #75 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_next_some(rest), (lambda found: (  #75 (line in Coconut source)
                    _go_on([*read, found.x[0]], resume(found.x[0]), found.x[1])  #76 (line in Coconut source)
                    if (isinstance)(found, Right)  #77 (line in Coconut source)
                    else _go_on(read, resume(read[0][:0]), _Return(found.x)))))  #78 (line in Coconut source)



        if not _coconut_match_check_0:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #64 (line in Coconut source)




@_coconut_tco  #82 (line in Coconut source)
def parse(parser: _Parser[T.Any]) -> Parser[T.Any, Maybe[Either[ParsingError, T.Any]]]:  #82 (line in Coconut source)
    """
    parse :: (Monad m, ParserInput a) => Parser a b -> Parser a m (Maybe (Either ParsingError b))
    -- Nothing at the end of the input
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(parseL(parser).__fmap__)(_coconut.operator.methodcaller("__fmap__", _coconut.operator.methodcaller("__fmap__", _coconut.operator.itemgetter((1)))))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def parseL(  #90 (line in Coconut source)
    parser: _Parser[T.Any]  #91 (line in Coconut source)
    ) -> Parser[T.Any, Maybe[Either[ParsingError, (_coconut.typing.Tuple[int, T.Any])]]]:  #92 (line in Coconut source)
    """
    parseL :: (Monad m, ParserInput a) => Parser a b -> Parser a m (Maybe (Either ParsingError (Int, b)))
    -- also gives how much the parser took
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(_coconut_partial(_parsed_one, parser))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseL)  #90 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def parsed(parser: _Parser[_coconut_typevar_A_0], p: Producer[T.Any, T.Any]) -> Producer[_coconut_typevar_A_0, T.Any]:  #100 (line in Coconut source)
    """
    parsed :: (Monad m, ParserInput a) => Parser a b -> Producer a m r -> Producer b m (Either (ParsingError, Producer a m r) r)
    -- everything until the end of the input, or until there's something that
    --  can't be parsed, which what's left starts with
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_each_parsed)(parser, _coconut.operator.itemgetter((1)), p)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #100 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def parsedL(  #109 (line in Coconut source)
    parser: _Parser[_coconut_typevar_A_1],  #110 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #111 (line in Coconut source)
    ) -> Producer[(_coconut.typing.Tuple[int, _coconut_typevar_A_1]), T.Any]:  #112 (line in Coconut source)
    """
    parsedL :: (Monad m, ParserInput a) => Parser a b -> Producer a m r -> Producer (Int, b) m (Either (ParsingError, Producer a m r) r)
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(_each_parsed)(parser, ident, p)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsedL)  #109 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _each_parsed(  #119 (line in Coconut source)
    parser: _Parser[T.Any],  #120 (line in Coconut source)
    select: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, T.Any])], T.Any],  #121 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #122 (line in Coconut source)
    ) -> Producer[T.Any, T.Any]:  #123 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(_parsed_one(parser, p)), _coconut_partial(_yield_parsed, parser, select))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_parsed)  #119 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def _yield_parsed(parser: _Parser[T.Any], select: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, T.Any])], T.Any], found: _Found) -> Producer[T.Any, T.Any]:  #127 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #127 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.tuple) and _coconut.len(found) == 2:  #127 (line in Coconut source)
                pass  #127 (line in Coconut source)
            else:  #127 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(found, found if not _coconut.isinstance(found, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #127 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #133 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 2 and _coconut.bool():  #133 (line in Coconut source)
            _coconut_case_item_0 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #133 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #133 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #133 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #133 (line in Coconut source)
            _coconut_case_rest_0 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
            return (bind)(yield_(select(x)), (lambda _: _each_parsed(parser, select, _coconut_case_rest_0)))  #134 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #135 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 2 and _coconut.bool():  #135 (line in Coconut source)
            _coconut_case_item_2 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #135 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Just)  #135 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_2))[0]  #135 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Left)  #135 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_3))[0]  #135 (line in Coconut source)
            _coconut_case_rest_1 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #135 (line in Coconut source)
            return _Return(Left((err, _coconut_case_rest_1)))  #135 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #136 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 2:  #136 (line in Coconut source)
            _coconut_case_rest_2 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #136 (line in Coconut source)
            return _coconut_case_rest_2.__fmap__(Right)  #136 (line in Coconut source)


        #: isEndOfParserInput :: (Monad m, ParserInput a) => Parser a m Bool
        raise _coconut.NotImplementedError  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('3 parser, select, found', {"parser": '_Parser[T.Any]', "select": '_coconut.typing.Callable[[(_coconut.typing.Tuple[int, T.Any])], T.Any]', "found": '_Found', "return": 'Producer[T.Any, T.Any]'})  #127 (line in Coconut source)
    def _yield_parsed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_sentinel  #127 (line in Coconut source)
        if not _coconut_match_check_1:  #133 (line in Coconut source)
            if not TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #133 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #133 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("parser" not in _coconut_match_kwargs) and ("select" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                    _coconut_match_set_name_parser = _coconut_match_args[0]  #133 (line in Coconut source)
                    _coconut_match_set_name_select = _coconut_match_args[1]  #133 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2]  #133 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2):  #133 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #133 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_10[1]  #133 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #133 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #133 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_temp_9[0]  #133 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_12, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #133 (line in Coconut source)
                                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                                    if _coconut_match_temp_13 is not None:  #133 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #133 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                            _coconut_match_check_1 = True  #133 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #133 (line in Coconut source)
                                        _coconut_match_check_1 = None  #133 (line in Coconut source)
                                        _coconut_match_left_out_1 = (_coconut_match_temp_12, Right, 'Right', 1, ())  #133 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #133 (line in Coconut source)
                                _coconut_match_check_1 = None  #133 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_11, Just, 'Just', 1, ())  #133 (line in Coconut source)
                if _coconut_match_check_1:  #133 (line in Coconut source)
                    parser = _coconut_match_set_name_parser  #133 (line in Coconut source)
                    select = _coconut_match_set_name_select  #133 (line in Coconut source)
                    x = _coconut_match_set_name_x  #133 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #133 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #133 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(parser, select, (Just(Right(x)), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(yield_(select(x)), (lambda _: _each_parsed(parser, select, rest)))  #134 (line in Coconut source)

        if not _coconut_match_check_1:  #135 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #135 (line in Coconut source)
                if _coconut_match_args_len == 3:  #135 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2]  #135 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2):  #135 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14[0]  #135 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_14[1]  #135 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_9 is _coconut_match_temp_15 or _coconut.isinstance(_coconut_match_temp_15, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #135 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_15 else _coconut_match_temp_15  # type: _coconut_matched_fields  #135 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #135 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_temp_16[0]  #135 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_17, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #135 (line in Coconut source)
                                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                                    if _coconut_match_temp_18 is not None:  #135 (line in Coconut source)
                                        _coconut_match_set_name_err = _coconut_match_temp_18[0]  #135 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                            _coconut_match_check_1 = True  #135 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #135 (line in Coconut source)
                                        _coconut_match_check_1 = None  #135 (line in Coconut source)
                                        _coconut_match_left_out_1 = (_coconut_match_temp_17, Left, 'Left', 1, ())  #135 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #135 (line in Coconut source)
                                _coconut_match_check_1 = None  #135 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_15, Just, 'Just', 1, ())  #135 (line in Coconut source)
                if _coconut_match_check_1:  #135 (line in Coconut source)
                    err = _coconut_match_set_name_err  #135 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #135 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #135 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, (Just(Left(err)), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(Left((err, rest)))  #135 (line in Coconut source)

        if not _coconut_match_check_1:  #136 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #136 (line in Coconut source)
                if _coconut_match_args_len == 3:  #136 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2]  #136 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2):  #136 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_19[1]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_1 = True  #136 (line in Coconut source)
                if _coconut_match_check_1:  #136 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #136 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #136 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, (_, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #136 (line in Coconut source)

                    return _coconut_tail_call_of(rest.__fmap__)(Right)  #136 (line in Coconut source)




        if not _coconut_match_check_1:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _yield_parsed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #127 (line in Coconut source)




isEndOfParserInput: Parser[T.Any, bool] = StateT(lambda p: fmap(  #140 (line in Coconut source)
    lambda found: ((False,  #141 (line in Coconut source)
        (seqM)(yield_(found.x[0]), found.x[1])) if (isinstance)(found, Right)  #142 (line in Coconut source)
        else (True, _Return(found.x))),  #143 (line in Coconut source)
    _next_some(p)))  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


__all__ = [  #149 (line in Coconut source)
    "parse",  #150 (line in Coconut source)
    "parsed",  #151 (line in Coconut source)
    "parseL",  #152 (line in Coconut source)
    "parsedL",  #153 (line in Coconut source)
    "isEndOfParserInput",  #154 (line in Coconut source)
    "ParserInput",  #155 (line in Coconut source)
    "ParsingError"]  #156 (line in Coconut source)
