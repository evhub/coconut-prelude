#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c1c7375

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/Tasty/CmdLine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.CmdLine: running a test suite with the options that it's given on
the command line and in the environment (TASTY_TIMEOUT=10s, for --timeout).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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




from prelude import _coconut_op_U3c_U2a_U2a_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #7 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Options.Applicative import Parser  #13 (line in Coconut source)
from prelude.Options.Applicative import execParser  #13 (line in Coconut source)
from prelude.Options.Applicative import header  #13 (line in Coconut source)
from prelude.Options.Applicative import helper  #13 (line in Coconut source)
from prelude.Options.Applicative import info  #13 (line in Coconut source)
from prelude.Options.Applicative.Common import mapParserOptions  #14 (line in Coconut source)
from prelude.Options.Applicative.Types import Nil  #15 (line in Coconut source)
from prelude.System.Environment import getEnvironment  #16 (line in Coconut source)
from prelude.System.Exit import exitFailure  #17 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #17 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #18 (line in Coconut source)
from prelude.System.IO import stderr  #18 (line in Coconut source)
from prelude.Test.Tasty.Core import TestTree  #19 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import Ingredient  #20 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import suiteOptions  #20 (line in Coconut source)
from prelude.Test.Tasty.Ingredients import tryIngredients  #20 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #21 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #21 (line in Coconut source)
from prelude.Test.Tasty.Options import singleOption  #21 (line in Coconut source)


class BadOption(Exception):  #24 (line in Coconut source)
    """
    data EnvOptionException = BadOption String String String
    """  #27 (line in Coconut source)

    def __init__(self, option: str, variable: str, value: str) -> None:  #29 (line in Coconut source)
        super().__init__(  #30 (line in Coconut source)
            f"Bad environment variable {variable}='{value}' (parsed as option {option})")  #31 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #30 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #30 (line in Coconut source)

def optionParser(options: _coconut.typing.Sequence[Option]) -> Parser[OptionSet]:  #35 (line in Coconut source)
    """
    optionParser :: [OptionDescription] -> ([String], Parser OptionSet)
    -- (without the warnings about odd optionCLParsers)
    """  #39 (line in Coconut source)
    return reduce(_coconut_partial(liftA2, mappend), map(_option_parser, options), Nil(OptionSet()))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionParser)  #35 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def _option_parser(description: Option) -> Parser[OptionSet]:  #43 (line in Coconut source)
    _coconut_where_tp_0 = description.optionType  #45 (line in Coconut source)
    _coconut_where_shown_0 = maybe(None, ident, _coconut_where_tp_0.__showDefaultValue__(_coconut_where_tp_0.__defaultValue__()))  #46 (line in Coconut source)
    _coconut_where_given_0 = mapParserOptions(  #47 (line in Coconut source)
        lambda o: o._replace(optProps=o.optProps._replace(propShowDefault=_coconut_where_shown_0)),  #48 (line in Coconut source)
        _coconut_where_tp_0.__optionCLParser__())  #49 (line in Coconut source)


    return _coconut_tail_call_of((alt))(((fmap)(singleOption, _coconut_where_given_0)), Nil(OptionSet()))  #44 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option_parser)  #43 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def suiteOptionParser(ingredients: _coconut.typing.Sequence[Ingredient], tree: TestTree) -> Parser[OptionSet]:  #53 (line in Coconut source)
    """
    suiteOptionParser :: [Ingredient] -> TestTree -> ([String], Parser OptionSet)
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(optionParser)(suiteOptions(ingredients, tree))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suiteOptionParser)  #53 (line in Coconut source)


@do  #60 (line in Coconut source)
@_coconut_lazy_annotated  #61 (line in Coconut source)
async def suiteEnvOptions(ingredients: _coconut.typing.Sequence[Ingredient], tree: TestTree) -> IO[OptionSet]:  #61 (line in Coconut source)
    """
    suiteEnvOptions :: [Ingredient] -> TestTree -> IO OptionSet
    -- the options in environment variables whose names start with TASTY_
    """  #65 (line in Coconut source)
    env = dict(await getEnvironment)  #66 (line in Coconut source)
    found = [  #67 (line in Coconut source)
        (tp, name, env[name])  #68 (line in Coconut source)
        for description in suiteOptions(ingredients, tree)  #69 (line in Coconut source)
        for tp in [description.optionType,]  #70 (line in Coconut source)
        for name in ["TASTY_" + tp.__optionName__.upper().replace("-", "_"),]  #71 (line in Coconut source)
        if name in env]  #72 (line in Coconut source)
    values = [  #74 (line in Coconut source)
        (tp.__parseValue__(text), tp.__optionName__, name, text)  #75 (line in Coconut source)
        for tp, name, text in found]  #76 (line in Coconut source)
    bad = [  #78 (line in Coconut source)
        BadOption(option, name, text)  #79 (line in Coconut source)
        for value, option, name, text in values  #80 (line in Coconut source)
        if value == nothing]  #81 (line in Coconut source)
    return throwIO(bad[0]) if bad else IO.__pure__(  #83 (line in Coconut source)
        reduce(  #84 (line in Coconut source)
            mappend,  #85 (line in Coconut source)
            [singleOption(x) for value, _, _, _ in values for x in value],  #86 (line in Coconut source)
            OptionSet()))  #87 (line in Coconut source)



@do  #92 (line in Coconut source)
@_coconut_lazy_annotated  #93 (line in Coconut source)
async def parseOptions(ingredients: _coconut.typing.Sequence[Ingredient], tree: TestTree) -> IO[OptionSet]:  #93 (line in Coconut source)
    """
    parseOptions :: [Ingredient] -> TestTree -> IO OptionSet
    """  #96 (line in Coconut source)
    parser = suiteOptionParser(ingredients, tree)  #97 (line in Coconut source)
    given: OptionSet = await execParser(  #98 (line in Coconut source)
        info((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U2a_U3e)(Nil(ident), helper), parser), header("Mmm... tasty test suite")))  #99 (line in Coconut source)
    from_env = await suiteEnvOptions(ingredients, tree)  #101 (line in Coconut source)
    return pure((mappend)(from_env, given))  #102 (line in Coconut source)



@do  #105 (line in Coconut source)
@_coconut_lazy_annotated  #106 (line in Coconut source)
async def defaultMainWithIngredients(  #106 (line in Coconut source)
    ingredients: _coconut.typing.Sequence[Ingredient],  #107 (line in Coconut source)
    tree: TestTree  #108 (line in Coconut source)
    ) -> IO[Unit]:  #109 (line in Coconut source)
    """
    defaultMainWithIngredients :: [Ingredient] -> TestTree -> IO ()
    -- runs a test suite, and exits
    """  #113 (line in Coconut source)
    options = await parseOptions(ingredients, tree)  #114 (line in Coconut source)
    _coconut_case_match_to_0 = tryIngredients(ingredients, options, tree)  #115 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #116 (line in Coconut source)
    if TYPE_CHECKING:  #116 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #116 (line in Coconut source)
        _coconut_match_set_name_run = _coconut.unmatched  #116 (line in Coconut source)
        run = _coconut.unmatched  #116 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #116 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #116 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_match_temp_0[0]  #116 (line in Coconut source)
            _coconut_case_match_check_0 = True  #116 (line in Coconut source)
    if _coconut_case_match_check_0:  #116 (line in Coconut source)
        run = _coconut_match_set_name_run  #116 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
        went_well = await run  #117 (line in Coconut source)
        return exitSuccess if went_well else exitFailure  #118 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #119 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #119 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #119 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #119 (line in Coconut source)
                _coconut_case_match_check_0 = True  #119 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
            return (seqM)(hPutStrLn(stderr, (  #120 (line in Coconut source)
                "No ingredients agreed to run. Something is wrong either with your ingredient set or the options.")),  #121 (line in Coconut source)
                exitFailure)  #122 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #115 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #115 (line in Coconut source)
                _coconut.match_already_handled()  #115 (line in Coconut source)
            else:  #115 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #115 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #115 (line in Coconut source)


__all__ = [  #125 (line in Coconut source)
    "BadOption",  #126 (line in Coconut source)
    "optionParser",  #127 (line in Coconut source)
    "suiteOptionParser",  #128 (line in Coconut source)
    "suiteEnvOptions",  #129 (line in Coconut source)
    "parseOptions",  #130 (line in Coconut source)
    "defaultMainWithIngredients"]  #131 (line in Coconut source)
