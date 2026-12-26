#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xec80311e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Hakyll/Core/Rules/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Rules (the hakyll package): what a site consists of.

    match_(
        "posts/*.md",
        route(setExtension("html")),
        compile_(markdownCompiler >>>= relativizeUrls),
    )
    create("archive.html", route(idRoute), compile_(archive()))

What's inside of a rule is any number of other ones, one after another, where
Haskell has a do block. (A do block of type Rules[Unit] works too.)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import liftIO  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.classes import seqM  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import ask  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import censor  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import get  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import local  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import modify  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import put  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import tell  #22 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import asCompiler  #31 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #31 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerTellDependencies  #31 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import AlwaysOutOfDate  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import Dependency  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import DependsOn  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #41 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #41 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import setVersion  #41 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import AnyPattern  #42 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import asPattern  #42 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import fromList  #42 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import Pattern  #42 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #48 (line in Coconut source)
from prelude.Hakyll.Core.Metadata import Metadata  #49 (line in Coconut source)
from prelude.Hakyll.Core.Routes import matchRoute  #50 (line in Coconut source)
from prelude.Hakyll.Core.Routes import Routes  #50 (line in Coconut source)
from prelude.Hakyll.Core.Rules.Internal import emptyRulesState  #51 (line in Coconut source)
from prelude.Hakyll.Core.Rules.Internal import Rules  #51 (line in Coconut source)
from prelude.Hakyll.Core.Rules.Internal import RuleSet  #51 (line in Coconut source)
from prelude.Hakyll.Core.Rules.Internal import RulesRead  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def allOf(*rules: T.Any) -> Rules[Unit]:  #59 (line in Coconut source)
    """
    allOf :: [Rules ()] -> Rules ()
    -- one after another
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(Rules.resolve)(reduce(seqM, rules, Rules.__pure__(())))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allOf)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _telling(rule_set: RuleSet) -> Rules[Unit]:  #67 (line in Coconut source)
    return _coconut_tail_call_of(Rules.over)(tell(rule_set))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_telling)  #67 (line in Coconut source)


@do  #70 (line in Coconut source)
async def _flush() -> Rules[Unit]:  #71 (line in Coconut source)
    """What the route and the compiler that there are so far mean for the items that they're for."""  #72 (line in Coconut source)
    state = await Rules.over(get)  #73 (line in Coconut source)
    await Rules.over(put(emptyRulesState))  #74 (line in Coconut source)
    if not ((isinstance)(state.rulesCompiler, Just)):  #75 (line in Coconut source)
        return pure(())  #76 (line in Coconut source)
    read: RulesRead = await Rules.over(ask)  #77 (line in Coconut source)
    names = [setVersion(read.rulesVersion, name) for name in read.rulesMatches]  #78 (line in Coconut source)
    routes = fromMaybe(Routes(()), state.rulesRoute)  #79 (line in Coconut source)
    return _telling(RuleSet(  #80 (line in Coconut source)
        matchRoute(fromList(names), routes),  #81 (line in Coconut source)
        tuple(((name, state.rulesCompiler.x) for name in names))))  #82 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flush)  #70 (line in Coconut source)


@do  #86 (line in Coconut source)
async def _inside(  #87 (line in Coconut source)
    change: _coconut.typing.Callable[[RulesRead], RulesRead],  #88 (line in Coconut source)
    rules: T.Tuple[T.Any, ...]  #89 (line in Coconut source)
    ) -> Rules[Unit]:  #90 (line in Coconut source)
    await _flush()  #91 (line in Coconut source)
    inner = allOf(*rules, _flush())  #92 (line in Coconut source)
    return Rules.over(local(change, inner.unRules))  #93 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #86 (line in Coconut source)


@do  #96 (line in Coconut source)
async def _matching(  #97 (line in Coconut source)
    pattern: Pattern,  #98 (line in Coconut source)
    names: Rules[T.List[Identifier]],  #99 (line in Coconut source)
    rules: T.Tuple[T.Any, ...]  #100 (line in Coconut source)
    ) -> Rules[Unit]:  #101 (line in Coconut source)
    await _telling(RuleSet(rulesPattern=pattern))  #102 (line in Coconut source)
    found = await names  #103 (line in Coconut source)
    await _telling(RuleSet(rulesResources=frozenset(found)))  #104 (line in Coconut source)
    return _inside(lambda read: read._replace(rulesMatches=found), rules)  #105 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matching)  #96 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def match_(pattern: AnyPattern, *rules: T.Any) -> Rules[Unit]:  #108 (line in Coconut source)
    """
    match :: Pattern -> Rules () -> Rules ()
    -- rules for the files that match a pattern
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(_matching)(asPattern(pattern), Rules.__getMatches__(asPattern(pattern)), rules)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def matchMetadata(  #116 (line in Coconut source)
    pattern: AnyPattern,  #117 (line in Coconut source)
    check: _coconut.typing.Callable[[Metadata], bool],  #118 (line in Coconut source)
    *rules: T.Any  #119 (line in Coconut source)
    ) -> Rules[Unit]:  #120 (line in Coconut source)
    """
    matchMetadata :: Pattern -> (Metadata -> Bool) -> Rules () -> Rules ()
    -- for those whose metadata is right, too
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_matching)(  #125 (line in Coconut source)
        asPattern(pattern),  #126 (line in Coconut source)
        Rules.__getAllMetadata__(asPattern(pattern)).__fmap__(  #127 (line in Coconut source)
            lambda pairs: [name for name, metadata in pairs if check(metadata)]),  #128 (line in Coconut source)
        rules)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchMetadata)  #116 (line in Coconut source)


if TYPE_CHECKING:  #134 (line in Coconut source)
    def _names(names: _coconut.typing.Union[Identifier, str, _coconut.typing.Sequence[(_coconut.typing.Union[Identifier, str])]]) -> T.List[Identifier]:  #134 (line in Coconut source)

        if _coconut.bool():  #136 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #136 (line in Coconut source)
            return [asIdentifier(_coconut_case_name_0),]  #136 (line in Coconut source)
        _coconut_case_names_0 = _coconut_sentinel  #137 (line in Coconut source)
        return [asIdentifier(name) for name in _coconut_case_names_0]  #137 (line in Coconut source)


else:  #134 (line in Coconut source)
    @_coconut_match_params('0 names', {"names": '_coconut.typing.Union[Identifier, str, _coconut.typing.Sequence[(_coconut.typing.Union[Identifier, str])]]', "return": 'T.List[Identifier]'})  #134 (line in Coconut source)
    def _names(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #136 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, (Identifier, str)):  #136 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_0  #136 (line in Coconut source)
                    if not _coconut_match_kwargs:  #136 (line in Coconut source)
                        _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                name = _coconut_match_set_name_name  #136 (line in Coconut source)

                return [asIdentifier(name),]  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("names" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("names")  #137 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_1  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                names = _coconut_match_set_name_names  #137 (line in Coconut source)

                return [asIdentifier(name) for name in names]  #137 (line in Coconut source)



        if _coconut_match_check_0 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _names', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




@_coconut_tco  #140 (line in Coconut source)
def create(  #140 (line in Coconut source)
    names: _coconut.typing.Union[Identifier, str, _coconut.typing.Sequence[(_coconut.typing.Union[Identifier, str])]],  #141 (line in Coconut source)
    *rules: T.Any  #142 (line in Coconut source)
    ) -> Rules[Unit]:  #143 (line in Coconut source)
    """
    create :: [Identifier] -> Rules () -> Rules ()
    -- rules for items (or just one) that there are no files for
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(_inside)(lambda read: read._replace(rulesMatches=_names(names)), rules)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(create)  #140 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def version(name: str, *rules: T.Any) -> Rules[Unit]:  #151 (line in Coconut source)
    """
    version :: String -> Rules () -> Rules ()
    -- rules for another version of the items that they're for
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_inside)(lambda read: read._replace(rulesVersion=Just(name)), rules)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(version)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def compile_(compiler: Compiler[Item[T.Any]]) -> Rules[Unit]:  #159 (line in Coconut source)
    """
    compile :: (Binary a, Writable a) => Compiler (Item a) -> Rules ()
    -- how to make the items that the rules are for
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(Rules.over)(modify(lambda state: state._replace(rulesCompiler=Just(asCompiler(compiler)))))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compile_)  #159 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def route(routes: Routes) -> Rules[Unit]:  #167 (line in Coconut source)
    """
    route :: Routes -> Rules ()
    -- where those items go
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(Rules.over)(modify(lambda state: state._replace(rulesRoute=Just(routes))))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(route)  #167 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def preprocess(io: IO[_coconut_typevar_A_0]) -> Rules[_coconut_typevar_A_0]:  #175 (line in Coconut source)
    """
    preprocess :: IO a -> Rules a
    -- an effect before anything is made
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(Rules.over)(liftIO(io))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preprocess)  #175 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def rulesExtraDependencies(dependencies: _coconut.typing.Sequence[Dependency], *rules: T.Any) -> Rules[Unit]:  #183 (line in Coconut source)
    """
    rulesExtraDependencies :: [Dependency] -> Rules a -> Rules a
    -- rules for items that also depend on something else
    """  #187 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def _coconut_lambda_0(compiler: Compiler[T.Any]):  #196 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(  #198 (line in Coconut source)
            compilerTellDependencies(  #196 (line in Coconut source)
            dependencies),  #197 (line in Coconut source)
            compiler)  #198 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Compiler": lambda: Compiler, "T": lambda: T})  #196 (line in Coconut source)



    _coconut_where_needing_0 = _coconut_lambda_0  #196 (line in Coconut source)


    return _coconut_tail_call_of(Rules.over)(censor(  #188 (line in Coconut source)
        lambda rule_set: rule_set._replace(rulesCompilers=tuple(  #189 (line in Coconut source)
            ((name, _coconut_where_needing_0(compiler)) for name, compiler in rule_set.rulesCompilers))),  #190 (line in Coconut source)
        allOf(*rules, Rules.over(modify(  #192 (line in Coconut source)
            lambda state: state._replace(rulesCompiler=state.rulesCompiler.__fmap__(_coconut_where_needing_0))  #193 (line in Coconut source)
        ))).unRules))  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rulesExtraDependencies)  #183 (line in Coconut source)


__all__ = [  #201 (line in Coconut source)
    "Rules",  #202 (line in Coconut source)
    "Dependency",  #203 (line in Coconut source)
    "DependsOn",  #204 (line in Coconut source)
    "AlwaysOutOfDate",  #205 (line in Coconut source)
    "allOf",  #206 (line in Coconut source)
    "match_",  #207 (line in Coconut source)
    "matchMetadata",  #208 (line in Coconut source)
    "create",  #209 (line in Coconut source)
    "version",  #210 (line in Coconut source)
    "compile_",  #211 (line in Coconut source)
    "route",  #212 (line in Coconut source)
    "preprocess",  #213 (line in Coconut source)
    "rulesExtraDependencies"]  #214 (line in Coconut source)
