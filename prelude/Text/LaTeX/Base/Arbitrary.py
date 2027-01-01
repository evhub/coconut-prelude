#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc99f5b54

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Arbitrary.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Base.Arbitrary: random LaTeX for prelude.Test.QuickCheck,
once this has been imported (HaTeX has it in Text.LaTeX.Base.Syntax).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.base.classes import fmap  #6 (line in Coconut source)
from prelude.base.classes import liftA2  #6 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.instances import instance  #7 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #9 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #9 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #9 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #9 (line in Coconut source)
from prelude.Test.QuickCheck import oneof  #9 (line in Coconut source)
from prelude.Test.QuickCheck import vectorOf  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Cm  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Dollar  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import DoubleDollar  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Em  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Ex  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import In  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import MOptArg  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import MParArg  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import MSymArg  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Measure  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Mm  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import OptArg  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import ParArg  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Parentheses  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Pt  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Square  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import SymArg  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXArg  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXBraces  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXCommS  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComment  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEmpty  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEnv  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXLineBreak  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXMath  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXSeq  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import protectString  #17 (line in Coconut source)

_LOWER = "".join(_coconut.map(chr, range(ord("a"), ord("z") + 1)))  #51 (line in Coconut source)
_LETTERS = _LOWER + _LOWER.upper()  #52 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def _several(least: int, most: int, gen: Gen[_coconut_typevar_A_0]) -> Gen[_coconut.typing.Sequence[_coconut_typevar_A_0]]:  #55 (line in Coconut source)
    return _coconut_tail_call_of(choose((  #55 (line in Coconut source)
        least, most  #56 (line in Coconut source)
        )).__bind__)(lambda n: vectorOf(n, gen))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_several)  #55 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _string(most: int, chars: str) -> Gen[str]:  #60 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #60 (line in Coconut source)
        "".join, _several(1, most, elements(chars)))  #61 (line in Coconut source)


#: The name of a command or an environment
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #60 (line in Coconut source)


arbitraryName: Gen[str] = _string(10, _LETTERS)  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

#: Text, with its special characters escaped
arbitraryRaw: Gen[str] = fmap(protectString, _string(20, _LETTERS + "\n-+*/!\".,:;'@? "))  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)

#: arbitrary :: Gen Measure
arbitraryMeasure: Gen[Measure] = elements([Pt, Mm, Cm, In, Ex, Em]).__bind__(  #72 (line in Coconut source)
    lambda unit: fmap(unit, arbitrary(float)))  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def arbitraryArg() -> Gen[TeXArg]:  #77 (line in Coconut source)
    """
    arbitrary :: Gen TeXArg
    """  #80 (line in Coconut source)
    _coconut_where_one_0 = arbitraryLaTeX(False)  #90 (line in Coconut source)
    _coconut_where_some_0 = fmap(tuple, _several(1, 5, _coconut_where_one_0))  #91 (line in Coconut source)


    return _coconut_tail_call_of(oneof)([  #81 (line in Coconut source)
        fmap(OptArg, _coconut_where_one_0),  #82 (line in Coconut source)
        fmap(MOptArg, _coconut_where_some_0),  #83 (line in Coconut source)
        fmap(SymArg, _coconut_where_one_0),  #84 (line in Coconut source)
        fmap(MSymArg, _coconut_where_some_0),  #85 (line in Coconut source)
        fmap(ParArg, _coconut_where_one_0),  #86 (line in Coconut source)
        fmap(MParArg, _coconut_where_some_0),  #87 (line in Coconut source)
        fmap(FixArg, _coconut_where_one_0)])  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryArg)  #77 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def arbitraryLaTeX(in_dollars: bool) -> Gen[LaTeX]:  #94 (line in Coconut source)
    """
    arbitraryLaTeX :: Bool -> Gen LaTeX
    -- mostly text, so that it doesn't get too big; there's no math inside of dollars
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(choose((0, 16)).__bind__)(_coconut_partial(_kind, in_dollars))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitraryLaTeX)  #94 (line in Coconut source)


_args: Gen[_coconut.typing.Sequence[TeXArg]] = choose((0, 5)).__bind__(  #102 (line in Coconut source)
    lambda n: fmap(tuple, vectorOf(n, arbitraryArg()) if n else pure([])))  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def _kind(in_dollars: bool, n: int) -> Gen[LaTeX]:  #107 (line in Coconut source)

        if _coconut.isinstance(in_dollars, _coconut.bool) and in_dollars is False and n == 0:  #109 (line in Coconut source)
            return pure(TeXEmpty())  #109 (line in Coconut source)
        if n == 1:  #110 (line in Coconut source)
            return liftA2(TeXComm, arbitraryName, _args)  #110 (line in Coconut source)
        if n == 2:  #111 (line in Coconut source)
            return fmap(TeXCommS, arbitraryName)  #111 (line in Coconut source)
        if n == 3:  #112 (line in Coconut source)
            return arbitraryName.__bind__(  #112 (line in Coconut source)
                lambda name: liftA2(_coconut_partial(TeXEnv, name), _args, arbitraryLaTeX(False)))  #113 (line in Coconut source)
        if _coconut.isinstance(in_dollars, _coconut.bool) and in_dollars is False and n == 4:  #115 (line in Coconut source)
            return oneof([  #115 (line in Coconut source)
                fmap(_coconut_partial(TeXMath, kind), arbitraryLaTeX(dollars))  #116 (line in Coconut source)
                for kind, dollars in [  #117 (line in Coconut source)
                    (Parentheses(), False),  #118 (line in Coconut source)
                    (Square(), False),  #119 (line in Coconut source)
                    (Dollar(), True),  #120 (line in Coconut source)
                    (DoubleDollar(), True)]])  #121 (line in Coconut source)
        if n == 5:  #124 (line in Coconut source)
            return liftA2(  #124 (line in Coconut source)
                TeXLineBreak, arbitrary(Maybe[Measure]), arbitrary(bool))  #125 (line in Coconut source)
        if n == 6:  #127 (line in Coconut source)
            _coconut_case_inside_0 = in_dollars  #127 (line in Coconut source)
            return fmap(TeXBraces, arbitraryLaTeX(_coconut_case_inside_0))  #127 (line in Coconut source)
        if n == 7:  #128 (line in Coconut source)
            return fmap(TeXComment, arbitraryRaw)  #128 (line in Coconut source)
        if n == 8:  #129 (line in Coconut source)
            _coconut_case_inside_1 = in_dollars  #129 (line in Coconut source)
            return liftA2(TeXSeq, arbitraryLaTeX(_coconut_case_inside_1), arbitraryLaTeX(_coconut_case_inside_1))  #129 (line in Coconut source)
        _coconut_case_item_0 = n  #130 (line in Coconut source)
        if _coconut.isinstance(in_dollars, _coconut.bool) and in_dollars is True and _coconut.bool():  #130 (line in Coconut source)
            assert (_coconut_case_item_0 == 0 or _coconut_case_item_0 == 4)  #130 (line in Coconut source)
            return arbitraryLaTeX(True)  #130 (line in Coconut source)
        return fmap(TeXRaw, arbitraryRaw)  #131 (line in Coconut source)


else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('2 in_dollars, n', {"in_dollars": 'bool', "n": 'int', "return": 'Gen[LaTeX]'})  #107 (line in Coconut source)
    def _kind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 2:  #109 (line in Coconut source)
                if (_coconut_match_args[0] is False) and (_coconut_match_args[1] == 0):  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)

                return _coconut_tail_call_of(pure)(TeXEmpty())  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                if _coconut_match_args[1] == 1:  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(TeXComm, arbitraryName, _args)  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 2:  #111 (line in Coconut source)
                if _coconut_match_args[1] == 2:  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(TeXCommS, arbitraryName)  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if _coconut_match_args_len == 2:  #112 (line in Coconut source)
                if _coconut_match_args[1] == 3:  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)

                return _coconut_tail_call_of(arbitraryName.__bind__)(  #112 (line in Coconut source)
                    lambda name: liftA2(_coconut_partial(TeXEnv, name), _args, arbitraryLaTeX(False)))  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 2:  #115 (line in Coconut source)
                if (_coconut_match_args[0] is False) and (_coconut_match_args[1] == 4):  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)

                return _coconut_tail_call_of(oneof)([  #115 (line in Coconut source)
                    fmap(_coconut_partial(TeXMath, kind), arbitraryLaTeX(dollars))  #116 (line in Coconut source)
                    for kind, dollars in [  #117 (line in Coconut source)
                        (Parentheses(), False),  #118 (line in Coconut source)
                        (Square(), False),  #119 (line in Coconut source)
                        (Dollar(), True),  #120 (line in Coconut source)
                        (DoubleDollar(), True)]])  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 2:  #124 (line in Coconut source)
                if _coconut_match_args[1] == 5:  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(  #124 (line in Coconut source)
                    TeXLineBreak, arbitrary(Maybe[Measure]), arbitrary(bool))  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("inside" not in _coconut_match_kwargs):  #127 (line in Coconut source)
                if _coconut_match_args[1] == 6:  #127 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_args[0]  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #127 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(TeXBraces, arbitraryLaTeX(inside))  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if _coconut_match_args_len == 2:  #128 (line in Coconut source)
                if _coconut_match_args[1] == 7:  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(TeXComment, arbitraryRaw)  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("inside" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                if _coconut_match_args[1] == 8:  #129 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_match_args[0]  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                inside = _coconut_match_set_name_inside  #129 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(TeXSeq, arbitraryLaTeX(inside), arbitraryLaTeX(inside))  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if _coconut_match_args_len == 2:  #130 (line in Coconut source)
                if _coconut_match_args[0] is True:  #130 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                _coconut_match_check_0 = False  #130 (line in Coconut source)
                if not _coconut_match_check_0:  #130 (line in Coconut source)
                    if _coconut_match_temp_0 == 0:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)

                if not _coconut_match_check_0:  #130 (line in Coconut source)
                    if _coconut_match_temp_0 == 4:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)

            if _coconut_match_check_0:  #130 (line in Coconut source)

                return _coconut_tail_call_of(arbitraryLaTeX)(True)  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if _coconut_match_args_len == 2:  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(TeXRaw, arbitraryRaw)  #131 (line in Coconut source)



        if _coconut_match_check_0 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _kind', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




@instance(Measure)  #134 (line in Coconut source)
class _MeasureArbitrary():  #135 (line in Coconut source)
    @staticmethod  #136 (line in Coconut source)
    def __arbitrary__() -> Gen[Measure]:  #137 (line in Coconut source)
        return arbitraryMeasure  #137 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #137 (line in Coconut source)

@instance(LaTeX)  #140 (line in Coconut source)
class _LaTeXArbitrary():  #141 (line in Coconut source)
    @staticmethod  #142 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def __arbitrary__() -> Gen[LaTeX]:  #143 (line in Coconut source)
        return _coconut_tail_call_of(arbitraryLaTeX)(False)  #143 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #143 (line in Coconut source)

@instance(TeXArg)  #146 (line in Coconut source)
class _ArgArbitrary():  #147 (line in Coconut source)
    @staticmethod  #148 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def __arbitrary__() -> Gen[TeXArg]:  #149 (line in Coconut source)
        return _coconut_tail_call_of(arbitraryArg)()  #149 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #149 (line in Coconut source)

__all__ = [  #152 (line in Coconut source)
    "arbitraryArg",  #153 (line in Coconut source)
    "arbitraryLaTeX",  #154 (line in Coconut source)
    "arbitraryMeasure",  #155 (line in Coconut source)
    "arbitraryName",  #156 (line in Coconut source)
    "arbitraryRaw"]  #157 (line in Coconut source)
