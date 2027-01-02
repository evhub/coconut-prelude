#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14ae772

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/bounds.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Finds the dependencies of a Haskell package that don't allow the newest version,
from its .cabal file and a list of what's newest, such as text-2.1.2, on lines of
their own:

    python -m prelude.examples.bounds mine.cabal newest.txt
    python -m prelude.examples.bounds mine.cabal newest.txt --allow  # the file, with new bounds

It keeps what's in the .cabal file, but not its comments and how it's laid out.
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #14 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #14 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #14 (line in Coconut source)
from prelude.base.do_notation import do  #15 (line in Coconut source)
from prelude.Control.Lens import over  #16 (line in Coconut source)
from prelude.Control.Lens import toListOf  #16 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #17 (line in Coconut source)
from prelude.Distribution.Fields import runParseResult  #18 (line in Coconut source)
from prelude.Distribution.Fields import showPError  #18 (line in Coconut source)
from prelude.Distribution.PackageDescription import Dependency  #19 (line in Coconut source)
from prelude.Distribution.PackageDescription import GenericPackageDescription  #19 (line in Coconut source)
from prelude.Distribution.PackageDescription import PackageIdentifier  #19 (line in Coconut source)
from prelude.Distribution.PackageDescription import PackageName  #19 (line in Coconut source)
from prelude.Distribution.PackageDescription.Parsec import parseGenericPackageDescription  #25 (line in Coconut source)
from prelude.Distribution.PackageDescription.PrettyPrint import showGenericPackageDescription  #26 (line in Coconut source)
from prelude.Distribution.Parsec import simpleParsec  #29 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #30 (line in Coconut source)
from prelude.Distribution.Types.Lens import targetBuildDepends  #31 (line in Coconut source)
from prelude.Distribution.Types.Lens import traverseBuildInfos  #31 (line in Coconut source)
from prelude.Distribution.Version import Version  #32 (line in Coconut source)
from prelude.Distribution.Version import VersionRange  #32 (line in Coconut source)
from prelude.Distribution.Version import alterVersion  #32 (line in Coconut source)
from prelude.Distribution.Version import majorBoundVersion  #32 (line in Coconut source)
from prelude.Distribution.Version import unionVersionRanges  #32 (line in Coconut source)
from prelude.Distribution.Version import withinRange  #32 (line in Coconut source)
from prelude.System.Environment import getArgs  #40 (line in Coconut source)
from prelude.System.Exit import die  #41 (line in Coconut source)
from prelude.Text.Layout.Table import defColSpec  #42 (line in Coconut source)
from prelude.Text.Layout.Table import gridString  #42 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    Newest = _coconut.TypeAliasType("Newest", 'T.Mapping[PackageName, Version]')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    Newest = _coconut_type_alias('Newest', 'T.Mapping[PackageName, Version]', _coconut.globals())  #44 (line in Coconut source)



def newestOf(listing: str) -> Newest:  #47 (line in Coconut source)
    """The newest version of each package, from a list with a package on each line."""  #48 (line in Coconut source)
    return {  #49 (line in Coconut source)
        found.pkgName: found.pkgVersion  #50 (line in Coconut source)
        for found in catMaybes(  #51 (line in Coconut source)
            [simpleParsec(PackageIdentifier, line) for line in listing.splitlines()])}  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newestOf)  #47 (line in Coconut source)


def isBehind(newest: Newest, dependency: Dependency) -> bool:  #57 (line in Coconut source)
    """Whether the dependency's bounds rule out the newest version."""  #58 (line in Coconut source)
    _coconut_where_name_0 = dependency.depPkgName  #60 (line in Coconut source)


    return _coconut_where_name_0 in newest and not withinRange(newest[_coconut_where_name_0], dependency.depVerRange)  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isBehind)  #57 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def behind(  #63 (line in Coconut source)
    newest: Newest,  #64 (line in Coconut source)
    package: GenericPackageDescription) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[PackageName, VersionRange])]:  #65 (line in Coconut source)
    """The dependencies that are behind, in any component, with their bounds."""  #67 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((name, prettyShow(bounds))) for [name, bounds] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #75 (line in Coconut source)
    else:  #68 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #68 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #68 (line in Coconut source)
                _coconut_match_set_name_bounds = _coconut.unmatched  #68 (line in Coconut source)
                name = _coconut.unmatched  #75 (line in Coconut source)
                bounds = _coconut.unmatched  #75 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #68 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, bounds))', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #68 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #68 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, bounds))', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_0[0]  #68 (line in Coconut source)
            _coconut_match_set_name_bounds = _coconut_match_temp_0[1]  #68 (line in Coconut source)
            if _coconut_match_kwargs:  #68 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, bounds))', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)
            name = _coconut_match_set_name_name  #68 (line in Coconut source)
            bounds = _coconut_match_set_name_bounds  #68 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #68 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, bounds))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #68 (line in Coconut source)
            return (name, prettyShow(bounds))  #75 (line in Coconut source)

    return _coconut_tail_call_of(sorted)(  #68 (line in Coconut source)
        frozenset(  #69 (line in Coconut source)
            ((dependency.depPkgName, dependency.depVerRange)  #70 (line in Coconut source)
            for info in toListOf(traverseBuildInfos, package)  #71 (line in Coconut source)
            for dependency in info.targetBuildDepends  #72 (line in Coconut source)
            if isBehind(newest, dependency))),  #73 (line in Coconut source)
        key=(((lambda _coconut_lambda_arg_0: ([((name, prettyShow(bounds))) for [name, bounds] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(behind)  #63 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def allowing(newest: Newest, dependency: Dependency) -> Dependency:  #79 (line in Coconut source)
    """The dependency, with bounds that also allow the newest major version."""  #80 (line in Coconut source)
    if isBehind(newest, dependency):  #88 (line in Coconut source)
        return _coconut_tail_call_of(dependency._replace)(  #82 (line in Coconut source)
                depVerRange=unionVersionRanges(  #83 (line in Coconut source)
                    dependency.depVerRange,  #84 (line in Coconut source)
                    majorBoundVersion(alterVersion(_coconut.operator.itemgetter((_coconut.slice(None, 2))), newest[dependency.depPkgName]))))  #85 (line in Coconut source)
    return dependency  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allowing)  #79 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def allowingAll(  #93 (line in Coconut source)
    newest: Newest,  #94 (line in Coconut source)
    package: GenericPackageDescription  #95 (line in Coconut source)
    ) -> GenericPackageDescription:  #96 (line in Coconut source)
    """The package, with bounds that allow the newest version of everything."""  #97 (line in Coconut source)
    return _coconut_tail_call_of(over)(  #98 (line in Coconut source)
        _coconut_forward_compose(targetBuildDepends, traverseBuildInfos),  #99 (line in Coconut source)
        lambda dependencies: [allowing(newest, dependency) for dependency in dependencies],  #100 (line in Coconut source)
        package)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allowingAll)  #93 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def table(newest: Newest, package: GenericPackageDescription) -> str:  #105 (line in Coconut source)
    return _coconut_tail_call_of(gridString)(  #106 (line in Coconut source)
        [defColSpec,] * 3, [(  #107 (line in Coconut source)
                prettyShow(name),  #110 (line in Coconut source)
                prettyShow(bounds),  #111 (line in Coconut source)
                f"newest is {prettyShow(newest[name])}")  #112 (line in Coconut source)
            for name, bounds in behind(newest, package)])  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #105 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def readPackage(path: str) -> IO[GenericPackageDescription]:  #119 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: open(path, "rb").read()), (_coconut_partial(_parsed, path)))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPackage)  #119 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _parsed(path: str, source: bytes) -> IO[GenericPackageDescription]:  #123 (line in Coconut source)
    _coconut_case_match_to_0 = runParseResult(parseGenericPackageDescription(source))[1]  #124 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
    if TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #125 (line in Coconut source)
        _coconut_match_set_name_package = _coconut.unmatched  #125 (line in Coconut source)
        package = _coconut.unmatched  #125 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #125 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #125 (line in Coconut source)
            _coconut_match_set_name_package = _coconut_match_temp_1[0]  #125 (line in Coconut source)
            _coconut_case_match_check_0 = True  #125 (line in Coconut source)
    if _coconut_case_match_check_0:  #125 (line in Coconut source)
        package = _coconut_match_set_name_package  #125 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(package)  #126 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #127 (line in Coconut source)
        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #127 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut.unmatched  #127 (line in Coconut source)
            errors = _coconut.unmatched  #127 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #127 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #127 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[0]  #127 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #127 (line in Coconut source)
                    _coconut_match_set_name_errors = _coconut_match_temp_3[1]  #127 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #127 (line in Coconut source)
        if _coconut_case_match_check_0:  #127 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #127 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #127 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((_, errors))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #127 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #127 (line in Coconut source)
            return _coconut_tail_call_of(die)("\n".join([showPError(path, e.perror) for e in errors]))  #128 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #124 (line in Coconut source)
        if TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #124 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #124 (line in Coconut source)
                _coconut.match_already_handled()  #124 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #124 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #124 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_0))[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #124 (line in Coconut source)
                    _coconut.match_already_handled()  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #124 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #124 (line in Coconut source)
            else:  #124 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #124 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #123 (line in Coconut source)


@do  #131 (line in Coconut source)
@_coconut_lazy_annotated  #132 (line in Coconut source)
async def main(args: _coconut.typing.Sequence[str]) -> IO[Unit]:  #132 (line in Coconut source)
    _coconut_case_match_to_1 = args  #133 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #134 (line in Coconut source)
    if TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #134 (line in Coconut source)
        _coconut_match_set_name_cabal = _coconut.unmatched  #134 (line in Coconut source)
        _coconut_match_set_name_listing = _coconut.unmatched  #134 (line in Coconut source)
        _coconut_match_set_name_options = _coconut.unmatched  #134 (line in Coconut source)
        cabal = _coconut.unmatched  #134 (line in Coconut source)
        listing = _coconut.unmatched  #134 (line in Coconut source)
        options = _coconut.unmatched  #134 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) >= 2):  #134 (line in Coconut source)
        _coconut_match_set_name_cabal = _coconut_case_match_to_1[0]  #134 (line in Coconut source)
        _coconut_match_set_name_listing = _coconut_case_match_to_1[1]  #134 (line in Coconut source)
        _coconut_match_temp_4 = _coconut.list(_coconut_case_match_to_1)[2:]  #134 (line in Coconut source)
        _coconut_match_set_name_options = _coconut_match_temp_4  #134 (line in Coconut source)
        _coconut_case_match_check_1 = True  #134 (line in Coconut source)
    if _coconut_case_match_check_1:  #134 (line in Coconut source)
        cabal = _coconut_match_set_name_cabal  #134 (line in Coconut source)
        listing = _coconut_match_set_name_listing  #134 (line in Coconut source)
        options = _coconut_match_set_name_options  #134 (line in Coconut source)
    if _coconut_case_match_check_1 and not (options in ([], ["--allow",])):  #134 (line in Coconut source)
        _coconut_case_match_check_1 = False  #134 (line in Coconut source)

    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #134 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [cabal, listing] + options\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #134 (line in Coconut source)
        if TYPE_CHECKING:  #134 (line in Coconut source)
            assert options in ([], ["--allow",])  #134 (line in Coconut source)
        package = await readPackage(cabal)  #135 (line in Coconut source)
        newest = newestOf(await readFile(listing))  #136 (line in Coconut source)
        return (  #137 (line in Coconut source)
            putStr(showGenericPackageDescription(allowingAll(newest, package)))  #138 (line in Coconut source)
            if options  #139 (line in Coconut source)
            else putStrLn(  #140 (line in Coconut source)
                table(newest, package) or "Everything allows the newest versions."))  #141 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #144 (line in Coconut source)
        return die(  #145 (line in Coconut source)
            "Usage: python -m prelude.examples.bounds PACKAGE.cabal NEWEST.txt [--allow]")  #146 (line in Coconut source)



if __name__ == "__main__":  #150 (line in Coconut source)
    unIO((bind)(getArgs, main))  #151 (line in Coconut source)
